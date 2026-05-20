# QAMedicalKG 项目整理报告

生成日期：2026-04-30

## 项目定位

这是一个基于 Python + Neo4j 的医疗知识图谱问答系统，同时包含毕业论文写作与插图生成材料。

核心运行链路：

1. `question_classifier.py` 识别实体并判断问题类型。
2. `question_parser.py` 将分类结果转换成 Cypher 查询。
3. `answer_search.py` 连接 Neo4j 并格式化答案。
4. `chatbot_graph.py` 提供命令行问答入口。
5. `web_app.py` 提供 Flask Web 问答、图谱浏览、疾病列表与疾病详情接口。
6. `build_medicalgraph.py` 将 `data/medical.json` 导入 Neo4j。

## 建议保留

### 核心代码

- `web_app.py`
- `chatbot_graph.py`
- `question_classifier.py`
- `question_parser.py`
- `answer_search.py`
- `build_medicalgraph.py`
- `config.py`
- `templates/index.html`

### 数据与词典

- `data/medical.json`
- `data/medical2.json`
- `dict/*.txt`

说明：`build_medicalgraph.py` 当前实际读取的是 `data/medical.json`，README 已同步为同一入口。

### 启动与环境脚本

- `setup_env.ps1`
- `start_all.ps1`
- `stop_all.ps1`
- `start_neo4j.ps1`
- `stop_neo4j.ps1`
- `start_web_app.ps1`
- `_start_neo4j_bg.ps1`
- `requirements-min.txt`
- `config.local.example.json`

### 论文相关材料

- `毕业论文/`
- `docs/`

说明：这些目录里既有正式论文文档，也有图表生成脚本、截图和中间图片。论文未定稿前不建议删除。

### WorkBuddy 记忆

- `.workbuddy/memory/MEMORY.md`
- `.workbuddy/memory/2026-04-28.md`
- `.workbuddy/memory/2026-04-29.md`

这些文件对理解之前的开发上下文有参考价值，建议暂时保留。

## 已识别的混乱来源

### 本地环境混入项目

- `.venv/`
- `runtime/`

这两个目录体积较大，适合本机运行，但不适合作为代码仓库内容。已经加入 `.gitignore`。

### IDE 与工具状态

- `.idea/`
- `.vs/`
- `.workbuddy/settings.local.json`

这些属于本机状态，不应进入正式仓库。已经加入 `.gitignore`。

### 生成产物

- `build/`
- `dist/`
- `__pycache__/`
- `tools/__pycache__/`
- `*.pyc`
- `*.log`

这些可以重新生成，不应长期混在源码里。已经加入 `.gitignore`。

### 敏感信息

- `config.local.json` 包含本地 Neo4j 密码。
- `CLAWVARD.md` 包含永久身份密钥，已从项目根目录移入 `.local/private/`。

## 后续建议

1. 统一数据版本：确认 `data/medical2.json` 和 `data/medical2.json.bak` 是否仍有保留价值，避免长期并存造成误用。
2. 拆分目录：将核心应用代码、论文材料、辅助工具分区，例如 `app/`、`scripts/`、`thesis/`、`tools/`。
3. 补充健康检查：给 Flask 接口和问答链路增加最小测试，避免重构时破坏问答功能。
4. 建立 Git 仓库：当前目录不是 Git 仓库，后续整理前建议初始化版本管理或先完整备份。
5. 继续移除机器绑定配置：启动脚本中仍包含固定 Java 路径，建议后续改成自动探测或配置项。
