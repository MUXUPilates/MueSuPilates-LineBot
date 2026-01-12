# 霂序官方LineBot 開發任務清單

## 專案目標
將原「樂彼皮拉提斯智能客服」重構為「霂序官方LineBot」，整合 MueSuPilatesBot.py 的查詢邏輯，更新 LINE Bot 設定。

---

## 任務拆分

### ✅ Phase 1: 系統分析 (已完成)
- [x] 解壓縮原始系統
- [x] 分析 Start.bat 啟動流程
- [x] 分析 line_bot_server.py 主邏輯
- [x] 分析 course_query.py 查詢邏輯
- [x] 了解 Flex Message 格式

**分析結果：**
- 原系統使用 Flask + LINE Bot SDK
- 透過 ngrok 建立隧道連接 LINE Webhook
- 使用 #1-#6 指令查詢不同功能
- 原系統查詢「樂彼皮拉提斯」三個場館
- 需要替換為「霂序皮拉提斯」單一場館

---

### 🔄 Phase 2: 建立新專案結構 (進行中)
- [x] 建立專案目錄
- [x] 建立 todo.md 任務清單
- [ ] 複製必要檔案（ngrok.exe, Start.bat 等）
- [ ] 建立新的 requirements.txt

**檔案清單：**
- ✅ todo.md - 任務追蹤
- ⏳ MueSuPilatesBot.py - 課程查詢核心
- ⏳ line_bot_server.py - LINE Bot 伺服器
- ⏳ line_bot_config.json - LINE Bot 配置
- ⏳ Start.bat - 啟動腳本
- ⏳ StopAll.bat - 停止腳本
- ⏳ requirements.txt - Python 依賴
- ⏳ README.md - 使用說明

---

### ⏳ Phase 3: 整合 MueSuPilatesBot.py
- [ ] 將 MueSuPilatesBot.py 整合到專案
- [ ] 修改類別方法以適配 LINE Bot 調用
- [ ] 實現 #1 指令：查詢可預約空堂
- [ ] 確保時間篩選邏輯正確（即日起到下個月最後一天）
- [ ] 確保輸出格式符合要求

**技術重點：**
- API 端點：`https://ec.bookfastpos.com/api/search/searchEventList?brandId=kBpErDy5Zx`
- 老師 ID：Gina (ywn4bqwRDq), Rita (rmRD1Jv5y6), Lia (kB5dGLXRj3)
- 狀態判斷：停課 (suspend), 額滿 (currentStudentAmt >= maxStudentAmt), 可預約 (normal)

---

### ⏳ Phase 4: 更新 LINE Bot 設定
- [ ] 更新 line_bot_config.json
  - Channel access token: `EudxPOalohce6LoOCMehHQa1+69k0RifCJjzd43zkqm6K5dehvCuQZpnKruTQjRc6SxwIvk86/fkICH1q0SCZ/e/3cKsfPOGeU3MazeibOyzgGRg9GgI3Olc0tl4loTMHtsHtHxoK3cDzAK6kuSPdwdB04t89/1O/w1cDnyilFU=`
  - Channel ID: `2008852444`
  - Channel secret: `3ff77cee5a0e065c80fab90c4bafeeb8`
- [ ] 修改 line_bot_server.py 的訊息處理邏輯
- [ ] 簡化指令系統（目前只需要 #1 查詢空堂）
- [ ] 設計 Flex Message 卡片格式

---

### ⏳ Phase 5: 清理與重構
- [ ] 刪除不需要的檔案
  - full_course_analysis.py（三館統計分析）
  - booking_info.py（預約資訊）
  - location_info.py（地點資訊）
  - teacher_info.py（師資資訊）
  - pricing_info.py（價格資訊）
  - beitun_pricing_info.py（北屯館價格）
  - taichung_pricing_info.py（台中館價格）
  - course_calibration.py（課程校準）
  - 按老師查詢.py（舊查詢邏輯）
  - TAIWAN 資料夾（地理資料）
  - 9月份台南館非公開的後台資料.xlsx
  - FLEX_MESSAGE_*.md（設計文件）
- [ ] 精簡 Start.bat 的提示訊息
- [ ] 更新 README.md 說明文件

**保留檔案：**
- ✅ MueSuPilatesBot.py
- ✅ line_bot_server.py
- ✅ line_bot_config.json
- ✅ Start.bat
- ✅ StopAll.bat
- ✅ requirements.txt
- ✅ README.md
- ✅ ngrok.exe
- ✅ debug_helper.py（日誌功能）

---

### ⏳ Phase 6: 測試
- [ ] 測試 MueSuPilatesBot.py 獨立運行
- [ ] 測試 Start.bat 啟動流程
- [ ] 測試 LINE Bot 伺服器啟動
- [ ] 測試 ngrok 隧道建立
- [ ] 模擬 LINE 訊息測試 #1 指令

---

### ⏳ Phase 7: 打包交付
- [ ] 確認所有檔案完整
- [ ] 建立最終版 README.md
- [ ] 使用 7z 壓縮打包
- [ ] 檔名：霂序官方LineBot.7z

---

## 開發紀錄

### 2026-01-12
- ✅ 解壓縮並分析原始系統
- ✅ 建立專案目錄和 todo.md
- 🔄 開始整合 MueSuPilatesBot.py

---

## 技術備註

### LINE Bot 指令系統
- `#1` - 查詢可預約空堂（主要功能）
- 未來可擴展：#2 查體驗課、#3 查地址、#4 查價格等

### 輸出格式範例
```
【霂序皮拉提斯 - 可預約空堂時段】
查詢時間: 2026-01-12 10:53:28
------------------------------

◆ Gina老師
01/19(一)：17:30
01/20(二)：17:30

◆ Rita老師
01/21(三)：13:29
```

### API 關鍵資訊
- Brand ID: `kBpErDy5Zx`
- API URL: `https://ec.bookfastpos.com/api/search/searchEventList`
- 請求方法: POST
- 回應格式: JSON

---

## 注意事項
1. 所有程式碼使用 UTF-8 編碼
2. 保持程式碼簡潔，移除不必要的功能
3. 確保 Windows 環境下可正常運行
4. ngrok 需要手動複製 HTTPS URL 到 LINE Developers Console
