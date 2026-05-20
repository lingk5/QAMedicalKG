# 创建论文所需的所有图表

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

# 截图目录
screenshot_dir = r'C:\Users\张阳扬\Desktop\QAMedicalKG\docs\screenshots'
thesis_dir = r'C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文'

# 加载论文
doc = Document(os.path.join(thesis_dir, '基于Python+neo4j的知识图谱医药问答系统的设计与实现_重写版.docx'))

# ==================== 图表文件创建 ====================

# 创建 Mermaid 脚本用于生成图表（可放在 docs/diagrams/ 目录）
os.makedirs(os.path.join(thesis_dir, 'diagrams'), exist_ok=True)

# 1. 普通用户用例图
usecase_mermaid = '''graph TD
    A((用户)) --> B[登录首页]
    B --> C[提问查询]
    B --> D[查看知识图谱]
    B --> E[浏览疾病列表]
    E --> F[查看疾病详情]
    
    C --> G[获取问答结果]
    D --> H[浏览图谱网络]
    F --> I[查看关联信息]
    
    style A fill:#e1f5fe
    style B fill:#b3e5fc
'''

# 2. 业务流程图1 - 问答流程
flow1_mermaid = '''flowchart LR
    subgraph 用户层
        U1[输入问题] --> U2[提交查询]
    end
    
    subgraph 系统层
        U2 --> P1[问题分类]
        P1 --> P2[实体识别]
        P2 --> P3[查询构建]
        P3 --> P4[Neo4j查询]
        P4 --> P5[结果排序]
    end
    
    subgraph 结果层
        P5 --> R1[格式化输出]
        R1 --> R2[返回答案]
    end
    
    style 用户层 fill:#e8f5e9
    style 系统层 fill:#fff3e0
    style 结果层 fill:#e3f2fd
'''

# 3. 系统总体架构图
arch_mermaid = '''graph TB
    subgraph 表示层
        W1[Web界面]
        W2[搜索组件]
        W3[可视化组件]
    end
    
    subgraph 业务逻辑层
        S1[问答引擎]
        S2[图谱服务]
        S3[数据服务]
        S4[实体识别]
    end
    
    subgraph 数据访问层
        D1[Neo4j图数据库]
        D2[JSON数据源]
        D3[词典文件]
    end
    
    W1 --> S1
    W2 --> S4
    W3 --> S2
    S1 --> D1
    S2 --> D1
    S4 --> D3
'''

print("Mermaid图表脚本已创建!")