# 優惠碼口袋｜Android PWA 部署與親友安裝指南

這份專案已經升級為 **Android PWA ＋ GitHub Actions 每月 1 號自動更新**，同時也完全相容原本的本機 `python server.py` 預覽模式。

---

## 步驟一：建立 GitHub 專案並上傳

1. 登入你的 GitHub，點右上角 **+** → **New repository**。
2. Repository name 填 `coupon-hub`（建議選 **Public**，這樣 GitHub Pages 與 GitHub Actions 每月自動爬蟲都 **完全免費**），不要勾選 Add README / .gitignore，按 **Create repository**。
3. 在電腦開啟 PowerShell，切到專案資料夾並執行以下指令（把 `<你的GitHub帳號>` 換成你自己的帳號）：

```powershell
cd C:\Users\user\.gemini\antigravity\scratch\coupon-hub
git init -b main
git add .
git commit -m "feat: Android PWA with monthly GitHub Actions auto-update"
git remote add origin https://github.com/<你的GitHub帳號>/coupon-hub.git
git push -u origin main
```

---

## 步驟二：開啟 GitHub Pages（只要點 1 次）

1. 打開剛剛建立的 GitHub 專案頁面 → 點上方分頁 **Settings** → 左側選單點 **Pages**。
2. 在 **Build and deployment → Source** 下拉選單選擇：**GitHub Actions**。
3. 切回上方分頁 **Actions**，點開 **Monthly Coupon Scrape & Deploy PWA** → 等約 1 分鐘跑完綠勾勾即可！
4. 你的專屬手機 App 網址就是：
   `https://<你的GitHub帳號>.github.io/coupon-hub/`

> **小提醒**：如果未來想不等到下個月 1 號、臨時想提前抓最新優惠，只要打開 GitHub → **Actions** → **Monthly Coupon Scrape & Deploy PWA** → 按右邊 **Run workflow**，等 1 分鐘全部朋友的手機打開就會看到最新優惠！

---

## 步驟三：在 Android 手機安裝成 App（傳給熟人也只要這 2 步）

1. 用 Android 手機的 **Chrome 瀏覽器** 打開上面的網址。
2. 點畫面上方出現的粉紅色 **「安裝 App」** 按鈕（或點 Chrome 右上角 `⋮` → **加到主畫面 / 安裝應用程式**）。
3. 幾秒後手機桌面與應用程式清單裡就會出現 **「優惠碼口袋」** 圖示，點開就是全螢幕獨立 App！

### 手機版貼心功能
- **一鍵複製 ＋ 極簡跳轉**：點優惠代碼完成複製（伴隨輕微震動回饋）後，底部黑色提示條會出現 **「去肯德基點餐 ↗ / 去 Uber Eats ↗ / 去 foodpanda ↗」** 快捷按鈕，想馬上點餐才點一下，絕不誤觸。
- **地下室離線也能查**：透過 Service Worker 自動快取畫面與最新 `coupons.json`，在百貨地下街沒訊號也能秒開查代碼。
- **本機收藏與手動新增**：存在各自手機裡，互不干擾，每月 1 號更新後已收藏的代碼也會自動保留。
