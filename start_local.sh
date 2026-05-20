#!/bin/bash
# QAMedicalKG 一键启动脚本
# 功能：杀残留进程 → 尝试 5050 → 失败则自动换 5051/5052 → 打开浏览器

PROJECT_DIR="/Users/a2914452089/Desktop/QAMedicalKG"
PYTHON="/usr/local/bin/python3"
LOG_FILE="$PROJECT_DIR/runtime/start.log"
PORTS=(5050 5051 5052 5053 5054)

# 1) 杀掉所有残留 web_app.py 进程
echo ">>> 清理残留进程..."
pkill -f "web_app.py" 2>/dev/null
sleep 1
# 确认杀干净
REMAIN=$(pgrep -f "web_app.py" 2>/dev/null)
if [ -n "$REMAIN" ]; then
    echo ">>> 强制杀残留进程: $REMAIN"
    kill -9 $REMAIN 2>/dev/null
    sleep 1
fi
echo "    清理完成"

# 2) 逐端口尝试启动
PORT=""
for p in "${PORTS[@]}"; do
    # 检查端口占用
    OCCUPIED=$(lsof -i :$p -P -n 2>/dev/null | grep LISTEN)
    if [ -n "$OCCUPIED" ]; then
        echo ">>> 端口 $p 已被占用，跳过"
        continue
    fi

    echo ">>> 尝试端口 $p ..."
    PORT=$p
    cd "$PROJECT_DIR"
    $PYTHON web_app.py 2>&1 &
    APP_PID=$!
    echo "    PID=$APP_PID, 等待启动..."

    # 最多等 12 秒
    for i in $(seq 1 12); do
        sleep 1
        HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:$p 2>/dev/null)
        if [ "$HTTP_CODE" = "200" ]; then
            echo ">>> 启动成功! PID=$APP_PID  端口=$p"
            echo ">>> 打开浏览器..."
            open "http://localhost:$p"
            echo ">>> 按 Ctrl+C 停止服务"
            # 保持脚本运行，Ctrl+C 时自动清理
            trap "echo '>>> 停止服务 (PID=$APP_PID)...'; kill $APP_PID 2>/dev/null; exit 0" SIGINT SIGTERM
            wait $APP_PID
            exit 0
        fi
    done

    # 启动失败，杀掉试试下一个端口
    echo ">>> 端口 $p 启动失败，杀掉进程尝试下一个..."
    kill $APP_PID 2>/dev/null
    wait $APP_PID 2>/dev/null
done

echo "!!! 所有端口尝试失败，请检查日志"
exit 1
