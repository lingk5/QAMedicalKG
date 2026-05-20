$ErrorActionPreference = "Continue"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$neo4jHome = Join-Path $root "runtime\neo4j-community-4.4.31"
$javaHome  = "C:\Program Files\Eclipse Adoptium\jre-11.0.30.7-hotspot"
$python    = Join-Path $root ".venv\Scripts\python.exe"
$lockFile  = Join-Path $neo4jHome "data\databases\store_lock"

# ============================================================
#  第一步：清理残留进程
# ============================================================
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  医疗知识图谱问答系统 - 一键启动" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "[1/5] 正在清理残留进程..." -ForegroundColor Yellow

# 杀掉占用端口的进程
$ports = @(5050, 7474, 7687)
foreach ($port in $ports) {
    $pids = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue |
            Select-Object -ExpandProperty OwningProcess -Unique |
            Where-Object { $_ -ne 0 }
    foreach ($pid in $pids) {
        try {
            $proc = Get-Process -Id $pid -ErrorAction SilentlyContinue
            if ($proc) {
                Stop-Process -Id $pid -Force
                Write-Host "  已杀掉占用端口 $port 的进程 (PID: $pid, $($proc.ProcessName))" -ForegroundColor DarkGray
            }
        } catch {}
    }
}

# 杀掉残留的 neo4j 相关 java 进程（通过命令行参数匹配 neo4j）
Get-WmiObject Win32_Process -Filter "Name='java.exe'" -ErrorAction SilentlyContinue | ForEach-Object {
    if ($_.CommandLine -like "*neo4j*") {
        try {
            Stop-Process -Id $_.ProcessId -Force
            Write-Host "  已杀掉残留 Neo4j Java 进程 (PID: $($_.ProcessId))" -ForegroundColor DarkGray
        } catch {}
    }
}

# 杀掉占用 5050 端口的 python 进程（Flask）
Get-WmiObject Win32_Process -Filter "Name='python.exe'" -ErrorAction SilentlyContinue | ForEach-Object {
    if ($_.CommandLine -like "*web_app*") {
        try {
            Stop-Process -Id $_.ProcessId -Force
            Write-Host "  已杀掉残留 Flask Python 进程 (PID: $($_.ProcessId))" -ForegroundColor DarkGray
        } catch {}
    }
}

# 等待进程完全退出
Start-Sleep -Seconds 2

# ============================================================
#  第二步：清理 Neo4j 锁文件
# ============================================================
Write-Host "[2/5] 正在清理 Neo4j 锁文件..." -ForegroundColor Yellow
if (Test-Path $lockFile) {
    Remove-Item $lockFile -Force
    Write-Host "  已删除 store_lock" -ForegroundColor DarkGray
} else {
    Write-Host "  无残留锁文件" -ForegroundColor DarkGray
}

# ============================================================
#  第三步：环境检查
# ============================================================
Write-Host "[3/5] 正在检查运行环境..." -ForegroundColor Yellow

$envOk = $true

if (-not (Test-Path $neo4jHome)) {
    Write-Host "  [ERROR] Neo4j 未找到: $neo4jHome" -ForegroundColor Red
    $envOk = $false
}

if (-not (Test-Path (Join-Path $javaHome "bin\java.exe"))) {
    Write-Host "  [ERROR] Java 未找到: $javaHome" -ForegroundColor Red
    $envOk = $false
}

if (-not (Test-Path $python)) {
    Write-Host "  [ERROR] Python venv 未找到: $python" -ForegroundColor Red
    $envOk = $false
}

if (-not $envOk) {
    Write-Host ""
    Write-Host "环境检查失败，请检查以上路径是否正确。" -ForegroundColor Red
    Write-Host "按任意键退出..."
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    exit 1
}

Write-Host "  环境检查通过" -ForegroundColor Green

# ============================================================
#  第四步：启动 Neo4j
# ============================================================
Write-Host "[4/5] 正在启动 Neo4j..." -ForegroundColor Yellow

$env:JAVA_HOME = $javaHome
$env:PATH = "$javaHome\bin;$env:PATH"

$neo4jProc = Start-Process -FilePath "$neo4jHome\bin\neo4j.bat" `
    -ArgumentList "console" `
    -WorkingDirectory $neo4jHome `
    -PassThru `
    -WindowStyle Minimized

Write-Host "  Neo4j 已启动 (PID: $($neo4jProc.Id))，等待数据库就绪..." -ForegroundColor DarkGray

# 轮询等待 Neo4j 就绪（最多等 60 秒）
$neo4jReady = $false
for ($i = 0; $i -lt 60; $i++) {
    Start-Sleep -Seconds 1

    # 检查 Neo4j 进程是否还活着
    if ($neo4jProc.HasExited) {
        Write-Host "  [ERROR] Neo4j 进程已异常退出！" -ForegroundColor Red
        Write-Host "  请查看日志: $neo4jHome\logs\debug.log" -ForegroundColor Red
        Write-Host "按任意键退出..."
        $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        exit 1
    }

    # 尝试连接 bolt 端口判断是否就绪
    try {
        $tcp = New-Object System.Net.Sockets.TcpClient
        $connect = $tcp.BeginConnect("127.0.0.1", 7687, $null, $null)
        $wait = $connect.AsyncWaitHandle.WaitOne(2000, $false)
        if ($wait -and $tcp.Connected) {
            $tcp.Close()
            $neo4jReady = $true
            break
        }
        $tcp.Close()
    } catch {}
}

if (-not $neo4jReady) {
    Write-Host "  [ERROR] Neo4j 启动超时（60秒），请检查日志" -ForegroundColor Red
    Write-Host "按任意键退出..."
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    exit 1
}

Write-Host "  Neo4j 已就绪" -ForegroundColor Green

# ============================================================
#  第五步：启动 Flask Web 应用
# ============================================================
Write-Host "[5/5] 正在启动 Flask Web 应用..." -ForegroundColor Yellow

Push-Location $root
try {
    $flaskProc = Start-Process -FilePath $python `
        -ArgumentList "web_app.py" `
        -WorkingDirectory $root `
        -PassThru

    Start-Sleep -Seconds 3

    # 检查 Flask 进程是否还活着
    if ($flaskProc.HasExited) {
        Write-Host "  [ERROR] Flask 启动失败！进程已退出。" -ForegroundColor Red
        Write-Host "按任意键退出..."
        $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        exit 1
    }

    # 尝试请求首页确认服务正常
    $retry = 0
    $webOk = $false
    while ($retry -lt 10) {
        try {
            $response = Invoke-WebRequest -Uri "http://127.0.0.1:5050/" `
                -UseBasicParsing -TimeoutSec 3
            if ($response.StatusCode -eq 200) {
                $webOk = $true
                break
            }
        } catch [System.Net.WebException] {
            # 继续重试
        }
        Start-Sleep -Seconds 1
        $retry++
    }

    if ($webOk) {
        Write-Host ""
        Write-Host "========================================" -ForegroundColor Green
        Write-Host "  启动成功！" -ForegroundColor Green
        Write-Host "========================================" -ForegroundColor Green
        Write-Host ""
        Write-Host "  Neo4j  浏览器: http://127.0.0.1:7474" -ForegroundColor White
        Write-Host "  Web应用地址:  http://127.0.0.1:5050" -ForegroundColor White
        Write-Host ""
        Write-Host "  Neo4j PID: $($neo4jProc.Id)" -ForegroundColor DarkGray
        Write-Host "  Flask PID:  $($flaskProc.Id)" -ForegroundColor DarkGray
        Write-Host ""
        Write-Host "  按 Ctrl+C 或关闭此窗口不会停止服务。" -ForegroundColor DarkGray
        Write-Host "  如需停止服务，请运行: .\stop_all.ps1" -ForegroundColor DarkGray
        Write-Host ""

        # 自动打开浏览器
        Start-Process "http://127.0.0.1:5050"
    } else {
        Write-Host "  [WARN] Flask 已启动但首页未响应，可能还在初始化中" -ForegroundColor Yellow
        Write-Host "  请稍后手动访问: http://127.0.0.1:5050" -ForegroundColor Yellow
    }
}
finally {
    Pop-Location
}
