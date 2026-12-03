@echo off
chcp 65001 >nul
echo 正在設定 Windows 工作排程：每月 1 號早上 09:00 自動抓取最新連鎖餐廳優惠代碼...
schtasks /create /tn "ChainRestaurantCouponMonthlyUpdate" /tr "python \"%~dp0scraper.py\"" /sc monthly /d 1 /st 09:00 /f
if %errorlevel% equ 0 (
    echo [成功] 已建立每月 1 號自動更新排程！
) else (
    echo [提示] 請嘗試以系統管理員身分執行，或直接保持程式啟動即可透過內建排程每月 1 號自動更新。
)
pause
