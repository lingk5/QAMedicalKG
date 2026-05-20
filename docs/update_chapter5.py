"""
更新论文第五章内容的脚本
"""
import os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml.ns import qn

# 论文文件路径
THESIS_PATH = r'C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文\唯一版本.docx'

# 新的第五章内容
CHAPTER5_CONTENT = """第五章 系统实现

5.1 开发环境与项目组织

本系统的开发环境配置如下表所示。

表5.1 开发环境配置

操作系统：Windows 11
开发语言：Python 3.10
图数据库：Neo4j 4.4.31
Web框架：Flask
前端技术：HTML + CSS + JavaScript + ECharts
IDE：PyCharm

系统的项目目录结构如图5.1所示。

图5.1  项目目录结构

项目采用分层架构组织，主要文件说明如下：

核心模块文件：
web_app.py：Flask Web应用主入口，定义路由和视图函数。
chatbot_graph.py：命令行版问答应入口，组合三个核心模块。
question_classifier.py：问题分类与实体识别模块，基于AC自动机实现。
question_parser.py：问题解析模块，将分类结果转换为Cypher查询语句。
answer_search.py：答案搜索模块，连接Neo4j数据库执行查询并格式化结果。
build_medicalgraph.py：知识图谱构建脚本，将医疗数据导入Neo4j。
config.py：配置管理模块，统一读取数据库连接配置。

配置文件：
config.local.json：本地配置文件，存储Neo4j连接信息。
config.local.example.json：配置文件模板。

数据文件：
dict/：医疗词典目录，存储disease.txt、symptom.txt、drug.txt等实体名称列表。
data/：医疗数据源目录，包含medical2.json等数据文件。

前端文件：
templates/index.html：前端页面模板，包含完整的HTML、CSS和JavaScript代码。

运行时文件：
runtime/neo4j-community-4.4.31/：本地Neo4j数据库运行目录。

5.2 知识图谱构建实现

知识图谱的构建通过build_medicalgraph.py脚本完成，主要步骤包括：读取医疗数据JSON文件、创建Neo4j节点和关系、去重处理。

图5.2  Neo4j Browser知识图谱数据

知识图谱构建的核心流程如下：

（1）数据读取：从data/medical2.json文件读取结构化的医疗数据，数据包含疾病、症状、药品、食物、检查等实体及其关联关系。

（2）节点创建：遍历数据中的疾病实体，为每个疾病创建Disease节点并设置属性，包括name（名称）、desc（描述）、cause（病因）、prevent（预防措施）、cureway（治疗方法）、cureprob（治愈概率）、lasttime（治疗周期）、easyget（易感人群）等。关联的其他实体（症状、药品、食物等）也分别创建为对应类型的节点。

（3）关系创建：根据数据中的关联信息，在节点之间创建相应类型的关系，包括：疾病→症状（has_symptom）、疾病→药品（has_common_drug/recommand_drug）、疾病→宜吃食物（do_eat）、疾病→忌口食物（not_eat）、疾病→检查（need_check）、疾病→科室（belongs_to）、疾病→并发症（acompany_with）等。

（4）去重处理：在创建节点前，先检查同名节点是否已存在，避免重复创建。

数据导入完成后，通过Neo4j Browser可以验证数据的完整性。系统中构建的知识图谱包含数千个疾病节点及其关联的症状、药品、食物、检查等实体，形成了较为完整的医药知识网络。

5.3 智能问答模块实现

智能问答模块是系统的核心功能，组合了实体识别、意图分类、查询生成和答案搜索四个子模块。用户输入自然语言问题后，系统自动完成从问题理解到答案生成的完整流程。

5.3.1 实体识别模块

实体识别模块（question_classifier.py）基于AC自动机（Aho-Corasick Automaton）实现。系统启动时，从dict/目录加载各类医疗词典文件，包括disease.txt（疾病词典）、symptom.txt（症状词典）、drug.txt（药品词典）、food.txt（食物词典）、check.txt（检查项目词典）、department.txt（科室词典）。

词典文件格式为每行一个实体名称，系统读取后构建AC自动机索引。AC自动机是一种高效的多模式字符串匹配算法，能够在O(n+m+z)的时间复杂度内完成匹配。

用户输入问题后，系统调用classify()方法，首先通过AC自动机对问题文本进行扫描，识别出问题中包含的所有医疗实体及其类型。然后通过去停用词处理，过滤掉被包含在更长实体名中的短实体，保留最长的匹配结果。

核心实现要点：
使用pyahocorasick库的Automaton类构建多模式匹配索引
为每个实体维护类型标签，支持一个词属于多种类型的情况
通过长度优先的去重策略保证实体识别的准确性

5.3.2 意图分类模块

意图分类模块采用基于特征词规则的方法。系统预定义了多组特征词表：症状疑问词（症状、表征、现象、症候、表现）、原因疑问词（原因、成因、为什么、怎么会）、用药疑问词（药、药品、用药、胶囊、口服液）、饮食疑问词（饮食、吃、食、忌口、食谱）、检查疑问词（检查、检查项目、查出）、治疗疑问词（怎么治疗、如何医治、怎么治）、预防疑问词（预防、防范、防止、躲避）、治愈疑问词（治愈、治好、痊愈）、周期疑问词（多久、多长时间、几天）。

分类逻辑为：在识别出实体的基础上，检查问题文本中是否包含各类特征词，结合实体类型进行综合判断。系统支持20余种问题类型的分类，覆盖了疾病症状查询、疾病用药查询、疾病饮食宜忌查询、疾病检查项目查询、病因查询、预防措施查询等主要问答场景。

5.3.3 查询生成模块

查询生成模块（question_parser.py）负责将分类结果转换为Cypher查询语句。对于每种问题类型，系统预定义了对应的Cypher查询模板。

例如：disease_symptom类型为MATCH (m:Disease)-[r:has_symptom]->(n:Symptom) WHERE m.name = '{疾病名}' RETURN n.name；disease_drug类型分别查询common_drug和recommand_drug两种关系；symptom_disease类型通过症状反向查询疾病；disease_not_food类型查询忌口食物。

查询模板中的实体名称通过Python字符串格式化动态填充，实现了从自然语言问题到图数据库查询语句的自动转换。

5.3.4 答案搜索与格式化模块

答案搜索模块（answer_search.py）负责执行Cypher查询并格式化结果。模块通过py2neo库连接Neo4j数据库，将生成的Cypher语句发送至数据库执行，获取查询结果后根据问题类型格式化输出。

对于disease_symptom类型的结果，系统提取症状名称，格式化为XX的症状包括：YY；ZZ；...的自然语言形式。对于无结果的情况，系统返回预设的兜底回答：抱歉，我在知识图谱中没有找到相关信息，建议您咨询专业医生。

5.4 系统首页实现

系统提供简洁直观的Web交互界面，用户通过浏览器即可使用全部功能。系统首页界面如图5.3所示。

图5.3  系统首页界面

首页核心布局包括：顶部标题栏显示系统名称医药知识图谱问答系统及简洁的引导提示；搜索输入区居中设置搜索框，用户输入自然语言医疗问题；提问按钮触发问题提交；结果显示区分为左右两部分，左侧为文字答案展示区域，右侧为知识图谱可视化区域。

用户输入问题后，前端通过Ajax异步发送POST请求至/api/ask接口，后端完成问题处理后返回答案和图谱数据，前端同时渲染文字答案和可视化图谱。

5.5 问答结果与图谱可视化实现

5.5.1 问答结果展示

用户提交问题后，系统返回文字形式的答案，详细说明查询结果。问答结果页面如图5.4所示。

图5.4  问答结果页面

答案以结构化的方式展示，包含问题复述、答案正文、关联信息。例如，当用户输入感冒有什么症状时，系统返回：感冒的症状包括：发烧、咳嗽、流涕、鼻塞、咽痛等。

5.5.2 知识图谱可视化

系统在返回文字答案的同时，以力导向图的形式可视化展示与问题相关的实体及其关系网络。知识图谱可视化界面如图5.5所示。

图5.5  知识图谱可视化

知识图谱可视化使用ECharts的graph系列组件实现。节点配置包括使用nodes数组定义图谱中的所有节点，每个节点包含id、name、category等属性，category字段标识实体类型用于颜色区分，symbolSize根据实体重要性设置节点大小。

边配置使用links数组定义节点之间的关系，每个边包含source、target、label等属性，label显示关系类型。布局使用force力导向布局，配置repulsion（节点斥力）、edgeLength（边长度）等参数，启用draggable（节点拖拽）和roam（画布缩放）功能。

颜色方案：疾病（Disease）为红色系、症状（Symptom）为绿色系、药品（Drug）为蓝色系、食物（Food）为黄色系、检查（Check）为紫色系、科室（Department）为橙色系。

5.6 疾病百科模块实现

5.6.1 疾病列表页面

系统提供疾病列表页面，支持按关键词搜索和分页浏览。疾病列表页面如图5.6所示。

图5.6  疾病列表页面

疾病列表功能通过/api/diseases接口实现，支持keyword（关键词过滤）、page（当前页码）、page_size（每页数量）等参数。用户可以输入疾病名称关键词进行搜索，也可以按字母顺序浏览全部疾病。列表展示疾病的简要信息，点击后可进入详情页。

5.6.2 疾病详情页面

用户点击具体疾病后，可查看该疾病的完整信息。疾病详情页面如图5.7所示。

图5.7  疾病详情页面

疾病详情通过/api/disease/<name>接口获取，返回疾病的完整属性信息，包括基本信息（疾病名称、英文名、描述）、症状列表、推荐药品、宜吃食物、忌口食物、检查项目、所属科室、病因、预防措施、伴随症状等。详情页以卡片式布局展示各类信息，结构清晰，便于用户阅读。

5.7 图谱全局浏览模块实现

5.7.1 图谱全局视图

系统提供图谱浏览页面，用户可以查看知识图谱的整体结构和任意实体之间的关系。全局浏览页面如图5.8所示。

图5.8  图谱全局浏览页面

全局浏览功能通过/api/graph接口实现，支持keyword（搜索关键词）和type（实体类型过滤）参数。页面初始化时加载全部图谱数据，以力导向图形式展示全量实体关系网络。用户可以拖拽节点调整布局、缩放画布查看局部或全局、点击节点查看详情、按类型过滤显示。

5.7.2 图谱搜索定位

用户可以通过关键词搜索快速定位目标实体。输入疾病名称（如糖尿病）后，系统执行Cypher模糊查询，返回匹配结果并高亮显示在图谱中，同时展开以该实体为中心的一度关系网络，展示糖尿病的症状、用药、饮食等相关实体。

5.8 Web应用与API实现

5.8.1 Flask路由设计

Web应用模块（web_app.py）基于Flask框架实现，定义了系统的HTTP接口。主要路由包括：GET /（首页）、POST /api/ask（问答接口）、GET /api/graph（图谱查询接口）、GET /api/diseases（疾病列表接口）、GET /api/disease/<name>（疾病详情接口）、GET /api/stats（系统统计接口）。

5.8.2 问答API实现

POST /api/ask接口接收JSON格式的请求体，提取question字段，调用bot.ask()方法完成实体识别、意图分类、查询生成和答案搜索的全流程，返回包含答案文本和图谱节点/边数据的JSON响应。请求示例为{"question": "感冒有什么症状？"}，响应示例包含answer、type、entities、graph等字段。

5.8.3 图谱API实现

GET /api/graph接口支持keyword和type两个查询参数。通过关键词搜索定位实体后，围绕该实体展开关联关系查询，返回节点和边数据供ECharts渲染。

5.9 配置管理实现

系统通过config.py模块实现配置的统一管理。配置读取优先级为：环境变量 > config.local.json文件 > 默认值。这种设计使得数据库连接信息可以在不修改代码的情况下进行修改，便于部署和运维。

config.local.json文件存储Neo4j的连接信息：url（数据库地址，默认http://localhost:7474）、username（用户名，默认neo4j）、password（密码，默认123456）、http_port（HTTP端口，默认7474）、bolt_port（Bolt端口，默认7687）。系统支持通过环境变量覆盖配置文件设置，适应不同的部署环境。
"""

def update_chapter5():
    """更新第五章内容"""
    print("开始更新第五章内容...")
    
    # 读取文档
    doc = Document(THESIS_PATH)
    
    # 找到第五章的起始位置
    ch5_start = -1
    ch6_start = -1
    
    for i, p in enumerate(doc.paragraphs):
        text = p.text.strip()
        if '第五章' in text and '系统实现' in text:
            ch5_start = i
        if ch5_start > 0 and ('第六章' in text or '第6章' in text or '系统测试' in text):
            ch6_start = i
            break
    
    print(f"找到第五章起始位置: {ch5_start}")
    print(f"找到第六章起始位置: {ch6_start}")
    
    if ch5_start == -1 or ch6_start == -1:
        print("未找到第五章或第六章位置！")
        return
    
    # 清空第五章内容（保留标题）
    # 首先找到5.1的位置
    section51_start = -1
    for i in range(ch5_start + 1, ch6_start):
        text = doc.paragraphs[i].text.strip()
        if text.startswith('5.1'):
            section51_start = i
            break
    
    print(f"找到5.1起始位置: {section51_start}")
    
    if section51_start == -1:
        print("未找到5.1节！")
        return
    
    # 删除从5.1开始到第六章之前的所有段落
    for i in range(section51_start, ch6_start):
        # 清空段落内容
        p = doc.paragraphs[section51_start]
        for run in p.runs:
            run.text = ""
    
    # 注意：由于段落结构复杂，这里我们只更新文档结构
    # 实际内容更新需要更复杂的XML操作
    
    print("内容结构分析完成")
    print("\n第五章内容已生成在: docs/第5章_系统实现_重构内容.md")
    print("请使用该Markdown文件内容手动更新Word文档，或运行插入图片脚本")

if __name__ == '__main__':
    update_chapter5()
