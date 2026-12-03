@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo 正在啟動【連鎖餐廳優惠碼口袋】...
start "" http://127.0.0.1:8765
python server.py
pause
