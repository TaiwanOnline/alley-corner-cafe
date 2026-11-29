# 巷口咖啡店 · Alley Corner Cafe

一個用手機為主的單頁式咖啡店 app（深色系），可直接「加到主畫面」全螢幕開啟。

純靜態網站，沒有建置流程、沒有相依套件。

## 本機預覽

```bash
python3 serve.py          # http://localhost:3000
```

`serve.py` 會用正確的 MIME type（`application/manifest+json`）送出 manifest，
這樣瀏覽器才會認得 PWA 設定。

## 內容

| 分頁 | 內容 |
| --- | --- |
| 首頁 | 店面照、營業狀態、今日豆單、本週甜點、店長推薦 |
| 菜單 | 手沖單品、義式咖啡、特調與甜點（價目為示範資料） |
| 故事 | 八坪轉角的由來、三個數字、夥伴介紹 |
| 造訪 | 位置示意圖、地址、營業時間、電話、Google Maps 與撥號按鈕 |

## 加到手機主畫面

- **iPhone（Safari）**：分享 → 加入主畫面
- **Android（Chrome）**：右上角選單 → 安裝應用程式

需要的檔案：

- `manifest.webmanifest` — 名稱、圖示、`display: standalone`
- `icons/` — 192 / 512 WebP 圖示，以及 iOS 用的 180 PNG
- `sw.js` — 離線快取（頁面走 network-first，圖片與圖示走 cache-first）
- `serve.py` — 本地預覽伺服器

> PWA 安裝需要 HTTPS（或 localhost）。

## 檔案

```
index.html               # 整個 app：HTML / CSS / JS 全部內嵌
manifest.webmanifest
sw.js
serve.py
gen_icons.py             # 產生 App 圖示的腳本（需要 Pillow）
icons/
images/
```

## 備註

店名、地址、電話、價目與人物皆為示範用的虛構資料，請替換成真實資訊後再上線。
