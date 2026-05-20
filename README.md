# QAMedicalKG 新手启动手册

这是一个基于 `Python + Neo4j` 的医疗知识图谱问答项目。

这份文档面向两类人：

- 第一次接手这个项目的人
- 后续需要重新部署、运行、维护这个项目的人

文档目标很直接：让你能尽快把项目跑起来，并知道后续该从哪里继续维护。

## 1. 项目功能简介

这个项目的核心流程是：

1. 用户输入医疗问题
2. 程序识别问题中的疾病、症状、药品、食物、检查项等实体
3. 程序判断问题类型
4. 程序把问题转换成 Cypher 查询
5. 从 Neo4j 图数据库中查询答案
6. 返回自然语言结果

一句话理解：这是一个医疗知识图谱问答系统。

## 2. 当前仓库结构

项目主要文件如下：

- [chatbot_graph.py](chatbot_graph.py)：问答主入口（命令行版）
- [question_classifier.py](question_classifier.py)：问题分类与实体识别
- [question_parser.py](question_parser.py)：把问题转为 Cypher 查询
- [answer_search.py](answer_search.py)：连接 Neo4j 并返回答案
- [build_medicalgraph.py](build_medicalgraph.py)：将医疗数据导入图数据库
- [config.py](config.py)：统一读取本地配置
- [config.local.json](config.local.json)：本地运行配置
- [requirements-min.txt](requirements-min.txt)：最小 Python 依赖
- [setup_env.ps1](setup_env.ps1)：一键安装最小依赖
- [web_app.py](web_app.py)：浏览器版问答服务入口（Flask）
- [start_all.ps1](start_all.ps1)：**一键启动全部服务（推荐）**
- [stop_all.ps1](stop_all.ps1)：**一键停止全部服务（推荐）**
- [start_neo4j.ps1](start_neo4j.ps1)：单独启动本地 Neo4j
- [stop_neo4j.ps1](stop_neo4j.ps1)：单独停止本地 Neo4j
- [start_web_app.ps1](start_web_app.ps1)：单独启动浏览器版问答页面

目录说明：

- [data](data)：医疗数据源
- [dict](dict)：疾病、症状、药品、食物等词典
- [prepare_data](prepare_data)：原始数据爬取与整理脚本
- [runtime](runtime)：本地 Neo4j 运行目录
- [tools](tools)：辅助工具，包括 Codex 代理启动器

## 3. 当前本地环境现状

这个仓库已经补好了本地可运行环境，适合 Windows 机器直接使用。

当前已就位的内容：

- Python 虚拟环境：[`.venv`](.venv)
- 本地 Neo4j：[`runtime/neo4j-community-4.4.31`](runtime/neo4j-community-4.4.31)
- Java 运行时：Temurin 11 JRE

### Python 最小依赖

项目最小依赖为：

- `py2neo`
- `pyahocorasick`
- `pymongo`
- `lxml`

这些依赖已经安装到本地虚拟环境中。

## 4. 启动项目

### 方式一：一键启动（推荐）

如果你已经有完整的环境和数据，只需要一条命令：

```powershell
cd <项目根目录>
powershell -ExecutionPolicy Bypass -File .\start_all.ps1
```

脚本会自动执行以下操作：

1. 清理残留的 Neo4j / Flask 进程
2. 删除 Neo4j 锁文件
3. 检查运行环境（Java、Python、Neo4j 路径）
4. 启动 Neo4j 并等待就绪
5. 启动 Flask Web 应用
6. 自动打开浏览器访问 [http://127.0.0.1:5050/](http://127.0.0.1:5050/)

停止服务：

```powershell
powershell -ExecutionPolicy Bypass -File .\stop_all.ps1
```

### 方式二：分步手动启动

如果需要分开调试，可以按顺序手动执行：

#### 第一步：进入项目目录

```powershell
cd <项目根目录>
```

#### 第二步：准备 Python 环境

```powershell
.\.venv\Scripts\Activate.ps1
```

如果 `.venv` 不存在，重新执行：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1
```

这个脚本会通过阿里云镜像安装最小依赖。

#### 第三步：启动 Neo4j

```powershell
powershell -ExecutionPolicy Bypass -File .\start_neo4j.ps1
```

启动后，浏览器访问：

[http://localhost:7474/](http://localhost:7474/)

#### 第四步：登录 Neo4j Browser

当前本地配置使用的是：

- 用户名：`neo4j`
- 密码：`123456`

这些信息来自：

- [config.local.json](config.local.json)

如果后续修改密码，请同步更新这个文件。

#### 第五步：导入图谱数据（仅首次需要）

如果数据库里还是空的，需要执行：

```powershell
.\.venv\Scripts\python .\build_medicalgraph.py
```

这个过程会把 `data/medical.json` 的内容写入 Neo4j。

注意：首次导入可能较慢。

#### 第六步：运行命令行版问答

```powershell
.\.venv\Scripts\python .\chatbot_graph.py
```

然后在命令行中输入问题，例如：

- `感冒有什么症状`
- `糖尿病不能吃什么`
- `头痛可能是什么病`

#### 第七步：运行浏览器版问答

```powershell
powershell -ExecutionPolicy Bypass -File .\start_web_app.ps1
```

启动后，在浏览器中访问：

[http://127.0.0.1:5050/](http://127.0.0.1:5050/)

页面包含：

- 问答输入框
- 答案展示区
- 知识图谱可视化区域
- 疾病列表与详情页

## 5. 配置说明

项目现在不会把 Neo4j 账号密码硬编码在主逻辑里，而是通过配置读取。

读取顺序如下：

1. 环境变量
2. `config.local.json`
3. 默认值

相关文件：

- [config.py](config.py)
- [config.local.example.json](config.local.example.json)
- [config.local.json](config.local.json)

支持的环境变量：

- `NEO4J_URL`
- `NEO4J_USERNAME`
- `NEO4J_PASSWORD`

## 6. 一键命令清单

### 安装最小依赖

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1
```

### 激活环境

```powershell
.\.venv\Scripts\Activate.ps1
```

### 一键启动全部服务（推荐）

```powershell
powershell -ExecutionPolicy Bypass -File .\start_all.ps1
```

### 一键停止全部服务（推荐）

```powershell
powershell -ExecutionPolicy Bypass -File .\stop_all.ps1
```

### 单独启动 Neo4j

```powershell
powershell -ExecutionPolicy Bypass -File .\start_neo4j.ps1
```

### 单独停止 Neo4j

```powershell
powershell -ExecutionPolicy Bypass -File .\stop_neo4j.ps1
```

### 构建图谱

```powershell
.\.venv\Scripts\python .\build_medicalgraph.py
```

### 启动命令行版问答

```powershell
.\.venv\Scripts\python .\chatbot_graph.py
```

### 单独启动浏览器版问答

```powershell
powershell -ExecutionPolicy Bypass -File .\start_web_app.ps1
```

## 7. 常见问题与应对措施

### 问题 1：Neo4j 启动报 `store_lock` 错误（最常见）

**现象：** 运行 `start_neo4j.ps1` 后看到类似日志：

```
ERROR  Error starting Neo4j database server
Caused by: FileLockException: Lock file has been locked by another process:
  .../data/databases/store_lock
INFO  Neo4j Server shutdown initiated by request
Unexpected process failure.
```

Flask 也会因为连不上数据库而无法启动。

**原因：** 上一次 Neo4j 没有正常关闭（比如直接关闭了终端窗口），残留的 Java 进程仍然持有数据库锁文件 `store_lock`。Neo4j 检测到锁被占用，拒绝启动。

**应对措施：**

方案 A — 使用一键脚本（推荐，自动处理）：

```powershell
powershell -ExecutionPolicy Bypass -File .\start_all.ps1
```

脚本会在启动前自动清理残留进程和锁文件。

方案 B — 手动处理：

```powershell
# 1. 杀掉所有残留的 Java 进程
Stop-Process -Name "java" -Force

# 2. 删除锁文件
Remove-Item "runtime\neo4j-community-4.4.31\data\databases\store_lock" -Force

# 3. 重新启动 Neo4j
powershell -ExecutionPolicy Bypass -File .\start_neo4j.ps1
```

**预防方法：** 不要直接关闭运行 Neo4j 的终端窗口。用 `Ctrl+C` 停止 Neo4j，或者运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\stop_all.ps1
```

---

### 问题 2：Flask 启动失败或 `http://127.0.0.1:5050/` 打不开

**现象：** 访问 `http://127.0.0.1:5050/` 显示 `ERR_CONNECTION_REFUSED` 或浏览器一直转圈。

**原因排查顺序：**

1. **Neo4j 是否已启动？** Flask 启动时会立刻连接 Neo4j，如果 Neo4j 没有运行，Flask 会初始化失败。
   - 解决：先确认 `http://localhost:7474/` 能打开，再启动 Flask

2. **端口 5050 是否被占用？** 上次 Flask 进程可能没有退出。
   - 解决：杀掉占用端口的进程
   ```powershell
   Get-NetTCPConnection -LocalPort 5050 -ErrorAction SilentlyContinue |
       Select-Object -ExpandProperty OwningProcess -Unique |
       ForEach-Object { Stop-Process -Id $_ -Force }
   ```

3. **是否报了 Python import 错误？** 可能缺少依赖包。
   - 解决：重新安装依赖
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\setup_env.ps1
   ```

4. **是否报了 Neo4j 锁文件错误？** 参见问题 1。

---

### 问题 3：浏览器打开 `http://localhost:7474/` 报错

如果看到：

- `ERR_CONNECTION_REFUSED`
- `localhost 拒绝建立连接`

通常不是浏览器问题，而是 Neo4j 没启动。

先执行：

```powershell
powershell -ExecutionPolicy Bypass -File .\start_neo4j.ps1
```

再刷新浏览器。如果仍然失败，参考问题 1 检查锁文件。

---

### 问题 4：Python 能运行，但回答为空

常见原因有两类：

- Neo4j 已启动，但图谱数据还没有导入
- 问题中的实体不在词典或图谱数据中

优先检查是否执行过：

```powershell
.\.venv\Scripts\python .\build_medicalgraph.py
```

还可以登录 [http://localhost:7474/](http://localhost:7474/)，执行 Cypher 查询确认数据量：

```cypher
MATCH (n:Disease) RETURN count(n)
MATCH (n:Symptom) RETURN count(n)
MATCH (n:Drug) RETURN count(n)
```

如果返回 0，说明数据没有导入。

---

### 问题 5：登录 Neo4j Browser 失败

先确认：

- 用户名是不是 `neo4j`
- 密码是不是和 [config.local.json](config.local.json) 一致（当前为 `123456`）

如果忘记密码或需要重置：

1. 停止 Neo4j
2. 找到 `runtime/neo4j-community-4.4.31/conf/neo4j.conf`
3. 删除或注释掉 `dbms.security.auth_enabled=false` 这一行前面的 `#`（设为无认证模式）
4. 重启 Neo4j，无需密码即可登录
5. 登录后在浏览器执行 `ALTER CURRENT USER SET PASSWORD FROM 'neo4j' TO '新密码'`

---

### 问题 6：重新装依赖太慢

项目的 [setup_env.ps1](setup_env.ps1) 已经默认使用阿里云镜像。

如果仍然很慢，可以手动设置：

```powershell
.\.venv\Scripts\pip install -r requirements-min.txt -i https://mirrors.aliyun.com/pypi/simple/
```

---

### 问题 7：`Unexpected process failure` 但日志没有 store_lock 错误

这种情况可能是：

- **Java 版本不对：** Neo4j 4.4 需要 Java 11，不能使用 Java 17+
- **端口冲突：** 7474 或 7687 端口被其他程序占用
- **磁盘空间不足：** Neo4j 启动需要写入日志和数据

查看详细日志定位：

```powershell
Get-Content runtime\neo4j-community-4.4.31\logs\debug.log -Tail 50
```

---

### 问题 8：Windows 提示「无法执行脚本，因为此系统禁止运行脚本」

这是因为 PowerShell 执行策略限制。

解决：

```powershell
powershell -ExecutionPolicy Bypass -File .\start_all.ps1
```

或者临时解除限制（仅当前终端会话）：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## 8. 交接建议

后续如果把项目交给别人，建议至少一起交接下面这几样东西：

1. 这份 README
2. [config.local.json](config.local.json)
3. [requirements-min.txt](requirements-min.txt)
4. [setup_env.ps1](setup_env.ps1)
5. [start_all.ps1](start_all.ps1)（一键启动）
6. [stop_all.ps1](stop_all.ps1)（一键停止）

如果接手人只想快速跑起来，最短路径就是：

1. 打开 PowerShell
2. 进入项目目录
3. 执行 `start_all.ps1`（自动清理 + 启动 Neo4j + 启动 Flask）
4. 等待浏览器自动打开

如果是全新环境，还需要多一步：

1. 执行 `setup_env.ps1` 安装 Python 依赖
2. 启动后执行 `build_medicalgraph.py` 导入图谱数据

## 9. 维护提醒

当前项目有两个现实情况，后续维护时要有心理准备：

### 文件存在中文乱码痕迹

部分老代码里中文注释和字符串有编码问题。

这不一定会立刻阻断运行，但后续如果要继续维护，建议统一整理编码。

### 这是一个偏旧技术栈的项目

当前为了兼容项目本身，选用的是：

- `py2neo 2021.2.4`
- `Neo4j 4.4.31`

这套组合的目标是稳定运行，不是追新。

如果后续要升级到更新的 Neo4j 或 Python 生态，建议单独做一次兼容性验证，不要直接覆盖现有环境。

## 10. Codex 辅助工具

项目里还带了一个 Windows 下的 Codex 代理启动器，默认代理端口是 `7890`。

相关文件：

- [tools/codex_proxy_app.py](tools/codex_proxy_app.py)
- [tools/launch_codex_proxy.ps1](tools/launch_codex_proxy.ps1)
- [tools/start_codex_proxy_gui.bat](tools/start_codex_proxy_gui.bat)
- 桌面程序：[dist/start_codex_proxy_gui.exe](dist/start_codex_proxy_gui.exe)

这个工具和项目运行本身没有强依赖，只是方便在 Windows 上更顺手地使用 Codex。
