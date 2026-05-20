from flask import Flask, jsonify, render_template, request

from question_classifier import QuestionClassifier
from question_parser import QuestionPaser
from answer_search import AnswerSearcher


FALLBACK_ANSWER = "没能理解您的问题，我数据量有限。可以换一种更直接的问法。"

app = Flask(__name__)


class WebQABot:
    def __init__(self):
        self.classifier = QuestionClassifier()
        self.parser = QuestionPaser()
        self.searcher = AnswerSearcher()

    def ask(self, question):
        question = (question or "").strip()
        if not question:
            return {
                "answer": "请输入一个问题。",
                "graph": {"nodes": [], "edges": []},
                "question_types": [],
                "entities": {},
            }

        classify_result = self.classifier.classify(question)
        if not classify_result:
            return {
                "answer": FALLBACK_ANSWER,
                "graph": {"nodes": [], "edges": []},
                "question_types": [],
                "entities": {},
            }

        sqls = self.parser.parser_main(classify_result)
        answers = self.searcher.search_main(sqls)
        answer = "\n".join(answers) if answers else FALLBACK_ANSWER
        graph = self.build_graph(classify_result)

        return {
            "answer": answer,
            "graph": graph,
            "question_types": classify_result.get("question_types", []),
            "entities": classify_result.get("args", {}),
        }

    def build_graph(self, classify_result):
        nodes = []
        edges = []
        seen_nodes = set()
        seen_edges = set()

        def add_node(node_id, label, group):
            if node_id in seen_nodes:
                return
            seen_nodes.add(node_id)
            nodes.append({"id": node_id, "label": label, "group": group})

        def add_edge(source, target, label):
            edge_key = (source, target, label)
            if edge_key in seen_edges:
                return
            seen_edges.add(edge_key)
            edges.append({"source": source, "target": target, "label": label})

        entities = classify_result.get("args", {})
        disease_names = [name for name, types in entities.items() if "disease" in types]
        symptom_names = [name for name, types in entities.items() if "symptom" in types]
        drug_names = [name for name, types in entities.items() if "drug" in types]
        food_names = [name for name, types in entities.items() if "food" in types]

        # 围绕疾病展开所有关联：症状、药品、食品、检查
        for disease_name in disease_names[:2]:
            add_node(disease_name, disease_name, "disease")
            rel_queries = [
                ("has_symptom", "n:Symptom", "symptom"),
                ("recommand_drug", "n:Drug", "drug"),
                ("do_eat", "n:Food", "food"),
                ("no_eat", "n:Food", "food"),
                ("need_check", "n:Check", "check"),
            ]
            for rel_type, target_pattern, group in rel_queries:
                rows = self.searcher.g.run(
                    f"MATCH (m:Disease)-[r:{rel_type}]->({target_pattern}) "
                    f"WHERE m.name=$name "
                    f"RETURN m.name, r.name, n.name LIMIT 8",
                    name=disease_name,
                ).data()
                for row in rows:
                    target_name = row["n.name"]
                    add_node(target_name, target_name, group)
                    add_edge(disease_name, target_name, row.get("r.name", ""))

        # 围绕症状反向查疾病
        for symptom_name in symptom_names[:2]:
            add_node(symptom_name, symptom_name, "symptom")
            rows = self.searcher.g.run(
                "MATCH (m:Disease)-[r:has_symptom]->(n:Symptom) "
                "WHERE n.name=$name RETURN m.name, n.name LIMIT 8",
                name=symptom_name,
            ).data()
            for row in rows:
                d_name = row["m.name"]
                add_node(d_name, d_name, "disease")
                add_edge(d_name, symptom_name, "症状")

        # 围绕药品反向查疾病
        for drug_name in drug_names[:2]:
            add_node(drug_name, drug_name, "drug")
            rows = self.searcher.g.run(
                "MATCH (m:Disease)-[r:recommand_drug]->(n:Drug) "
                "WHERE n.name=$name RETURN m.name, n.name LIMIT 8",
                name=drug_name,
            ).data()
            for row in rows:
                d_name = row["m.name"]
                add_node(d_name, d_name, "disease")
                add_edge(d_name, drug_name, "药品")

        # 围绕食品反向查疾病
        for food_name in food_names[:2]:
            add_node(food_name, food_name, "food")
            rows = self.searcher.g.run(
                "MATCH (m:Disease)-[r:do_eat]->(n:Food) WHERE n.name=$name "
                "RETURN m.name, n.name LIMIT 5 "
                "UNION "
                "MATCH (m:Disease)-[r:no_eat]->(n:Food) WHERE n.name=$name "
                "RETURN m.name, n.name LIMIT 5",
                name=food_name,
            ).data()
            for row in rows:
                d_name = row["m.name"]
                add_node(d_name, d_name, "disease")
                add_edge(d_name, food_name, "食品")

        return {"nodes": nodes, "edges": edges}


bot = WebQABot()


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/ask")
def ask():
    payload = request.get_json(silent=True) or {}
    question = payload.get("question", "")
    return jsonify(bot.ask(question))


@app.get("/api/stats")
def stats():
    """返回图谱数据统计"""
    g = bot.searcher.g
    try:
        disease_count = g.run("MATCH (n:Disease) RETURN count(n) AS c").data()[0]["c"]
        symptom_count = g.run("MATCH (n:Symptom) RETURN count(n) AS c").data()[0]["c"]
        drug_count = g.run("MATCH (n:Drug) RETURN count(n) AS c").data()[0]["c"]
        food_count = g.run("MATCH (n:Food) RETURN count(n) AS c").data()[0]["c"]
        check_count = g.run("MATCH (n:Check) RETURN count(n) AS c").data()[0]["c"]
        rel_count = g.run("MATCH ()-[r]->() RETURN count(r) AS c").data()[0]["c"]
        return jsonify({
            "disease": disease_count,
            "symptom": symptom_count,
            "drug": drug_count,
            "food": food_count,
            "check": check_count,
            "relations": rel_count,
        })
    except Exception:
        return jsonify({})


@app.get("/api/graph")
def graph():
    """返回图谱数据，支持 keyword 搜索和 type 过滤"""
    keyword = request.args.get("keyword", "").strip()
    type_filter = request.args.get("type", "").strip()
    limit = int(request.args.get("limit", 50))

    g = bot.searcher.g
    nodes = []
    edges = []
    seen_nodes = set()

    def add_node(node_id, label, group):
        if node_id in seen_nodes:
            return
        seen_nodes.add(node_id)
        nodes.append({"id": node_id, "label": label, "group": group})

    def add_edge(source, target, label, edge_type):
        edge_key = (source, target, label)
        edges.append({"source": source, "target": target, "label": label, "type": edge_type})

    try:
        # 如果有关键词，以关键词为中心展开
        if keyword:
            # 先找匹配的疾病/症状
            for label, group in [("Disease", "disease"), ("Symptom", "symptom"),
                                   ("Drug", "drug"), ("Food", "food"),
                                   ("Check", "check")]:
                if type_filter and type_filter != group:
                    continue
                rows = g.run(
                    f"MATCH (n:{label}) WHERE n.name CONTAINS $kw RETURN n.name AS name LIMIT 5",
                    kw=keyword
                ).data()
                for row in rows:
                    name = row["name"]
                    add_node(name, name, group)

            # 围绕节点展开关联
            for node_id in list(seen_nodes)[:10]:
                for rel_type, edge_label in [
                    ("has_symptom", "症状"),
                    ("recommand_drug", "用药"),
                    ("do_eat", "宜吃"),
                    ("no_eat", "忌吃"),
                    ("need_check", "检查"),
                    ("belongs_to", "科室"),
                    ("cause", "病因"),
                    ("prevent", "预防"),
                    ("acompany_with", "伴随"),
                ]:
                    rows = g.run(
                        f"MATCH (m)-[r:{rel_type}]->(n) WHERE m.name=$name OR n.name=$name "
                        f"RETURN m.name AS src, n.name AS tgt, '$rel_type' AS rel, "
                        f"'$edge_label' AS label LIMIT $limit",
                        name=node_id, limit=limit
                    ).data()
                    for row in rows:
                        src = row["src"]
                        tgt = row["tgt"]
                        rel_group = "disease"
                        for gl, gn in [("Disease", "disease"), ("Symptom", "symptom"),
                                        ("Drug", "drug"), ("Food", "food"),
                                        ("Check", "check"), ("Department", "department")]:
                            if g.run(f"MATCH (n:{gl}) WHERE n.name=$n RETURN n.name LIMIT 1", n=src).data():
                                rel_group = gn
                                break
                        add_node(src, src, rel_group)
                        add_node(tgt, tgt, rel_group)
                        add_edge(src, tgt, edge_label, rel_type)
        else:
            # 随机采样全量图谱
            import random
            all_diseases = [r["name"] for r in g.run(
                "MATCH (n:Disease) RETURN n.name AS name"
            ).data()]
            sample = random.sample(all_diseases, min(limit, len(all_diseases)))
            for disease_name in sample:
                add_node(disease_name, disease_name, "disease")
                for rel_type, edge_label in [
                    ("has_symptom", "症状"), ("recommand_drug", "用药"),
                    ("do_eat", "宜吃"), ("no_eat", "忌吃"),
                ]:
                    rows = g.run(
                        f"MATCH (m:Disease)-[r:{rel_type}]->(n) "
                        f"WHERE m.name=$name RETURN m.name, n.name, '$edge_label' AS label, '$rel_type' AS etype "
                        f"LIMIT 5",
                        name=disease_name
                    ).data()
                    for row in rows:
                        tgt = row["n.name"]
                        tgt_group = "symptom"
                        if rel_type in ("recommand_drug",): tgt_group = "drug"
                        if rel_type in ("do_eat", "no_eat"): tgt_group = "food"
                        add_node(tgt, tgt, tgt_group)
                        add_edge(disease_name, tgt, edge_label, rel_type)

        return jsonify({"nodes": nodes, "edges": edges})
    except Exception as e:
        return jsonify({"nodes": [], "edges": [], "error": str(e)})


@app.get("/api/diseases")
def diseases():
    """疾病列表，支持搜索和分页"""
    keyword = request.args.get("keyword", "").strip()
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 12))

    g = bot.searcher.g
    try:
        if keyword:
            count_rows = g.run(
                "MATCH (n:Disease) WHERE n.name CONTAINS $kw RETURN count(n) AS c", kw=keyword
            ).data()
            total = count_rows[0]["c"] if count_rows else 0
            rows = g.run(
                "MATCH (n:Disease) WHERE n.name CONTAINS $kw "
                "RETURN n.name AS name ORDER BY n.name SKIP $skip LIMIT $limit",
                kw=keyword, skip=(page - 1) * page_size, limit=page_size
            ).data()
        else:
            count_rows = g.run("MATCH (n:Disease) RETURN count(n) AS c").data()
            total = count_rows[0]["c"] if count_rows else 0
            rows = g.run(
                "MATCH (n:Disease) RETURN n.name AS name "
                "ORDER BY n.name SKIP $skip LIMIT $limit",
                skip=(page - 1) * page_size, limit=page_size
            ).data()

        return jsonify({
            "items": [r["name"] for r in rows],
            "total": total,
            "page": page,
            "page_size": page_size,
        })
    except Exception as e:
        return jsonify({"items": [], "total": 0, "error": str(e)})


@app.get("/api/disease/<name>")
def disease_detail(name):
    """单个疾病的完整详情"""
    import urllib.parse
    name = urllib.parse.unquote(name)
    g = bot.searcher.g
    try:
        detail = {}

        # 基本描述
        desc_rows = g.run(
            "MATCH (n:Disease {name:$name}) RETURN n.desc AS desc", name=name
        ).data()
        detail["desc"] = desc_rows[0]["desc"] if desc_rows else "暂无描述"

        # 科室
        dept_rows = g.run(
            "MATCH (n:Disease {name:$name})-[r:belongs_to]->(d:Department) RETURN d.name AS name",
            name=name
        ).data()
        detail["departments"] = [r["name"] for r in dept_rows]

        # 症状
        symptom_rows = g.run(
            "MATCH (n:Disease {name:$name})-[r:has_symptom]->(s:Symptom) RETURN s.name AS name",
            name=name
        ).data()
        detail["symptoms"] = [r["name"] for r in symptom_rows]

        # 药品
        drug_rows = g.run(
            "MATCH (n:Disease {name:$name})-[r:recommand_drug]->(d:Drug) RETURN d.name AS name",
            name=name
        ).data()
        detail["drugs"] = [r["name"] for r in drug_rows]

        # 推荐食品
        food_rows = g.run(
            "MATCH (n:Disease {name:$name})-[r:do_eat]->(f:Food) RETURN f.name AS name",
            name=name
        ).data()
        detail["good_foods"] = [r["name"] for r in food_rows]

        # 忌口食品
        bad_food_rows = g.run(
            "MATCH (n:Disease {name:$name})-[r:no_eat]->(f:Food) RETURN f.name AS name",
            name=name
        ).data()
        detail["bad_foods"] = [r["name"] for r in bad_food_rows]

        # 检查
        check_rows = g.run(
            "MATCH (n:Disease {name:$name})-[r:need_check]->(c:Check) RETURN c.name AS name",
            name=name
        ).data()
        detail["checks"] = [r["name"] for r in check_rows]

        # 病因
        cause_rows = g.run(
            "MATCH (n:Disease {name:$name})-[r:cause]->(c) RETURN c.name AS name",
            name=name
        ).data()
        detail["causes"] = [r["name"] for r in cause_rows]

        # 预防
        prevent_rows = g.run(
            "MATCH (n:Disease {name:$name})-[r:prevent]->(p) RETURN p.name AS name",
            name=name
        ).data()
        detail["prevents"] = [r["name"] for r in prevent_rows]

        # 伴随症状
        acomp_rows = g.run(
            "MATCH (n:Disease {name:$name})-[r:acompany_with]->(s:Symptom) RETURN s.name AS name",
            name=name
        ).data()
        detail["acompany_with"] = [r["name"] for r in acomp_rows]

        return jsonify(detail)
    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)
