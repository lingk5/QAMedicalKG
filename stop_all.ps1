$ErrorActionPreference = "Continue"

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  停止医疗知识图谱问答系统" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 杀掉 Neo4j 相关的 java 进程
Write-Host "[1/2] 正在停止 Neo4j..." -ForegroundColor Yellow
$neo4jKilled = 0
Get-WmiObject Win32_Process -Filter "Name='java.exe'" -ErrorAction SilentlyContinue | ForEach-Object {
    if ($_.CommandLine -like "*neo4j*") {
        try {
            Stop-Process -Id $_.ProcessId -Force
            $neo4jKilled++
        } catch {}
    }
}
if ($neo4jKilled -gt 0) {
    Write-Host "  已停止 $neo4jKilled 个 Neo4j 进程" -ForegroundColor Green
} else {
    Write-Host "  没有发现运行中的 Neo4j 进程" -ForegroundColor DarkGray
}

# 杀掉 Flask 的 python 进程
Write-Host "[2/2] 正在停止 Flask..." -ForegroundColor Yellow
$flaskKilled = 0
Get-WmiObject Win32_Process -Filter "Name='python.exe'" -ErrorAction SilentlyContinue | ForEach-Object {
    if ($_.CommandLine -like "*web_app*") {
        try {
            Stop-Process -Id $_.ProcessId -Force
            $flaskKilled++
        } catch {}
    }
}
if ($flaskKilled -gt 0) {
    Write-Host "  已停止 $flaskKilled 个 Flask 进程" -ForegroundColor Green
} else {
    Write-Host "  没有发现运行中的 Flask 进程" -ForegroundColor DarkGray
}

# 清理锁文件
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$lockFile = Join-Path $root "runtime\neo4j-community-4.4.31\data\databases\store_lock"
Start-Sleep -Seconds 1
if (Test-Path $lockFile) {
    Remove-Item $lockFile -Force
    Write-Host "  已清理锁文件" -ForegroundColor DarkGray
}

Write-Host ""
Write-Host "所有服务已停止。" -ForegroundColor Green
Write-Host ""
