# 霂序皮拉提斯 LINE Bot 課程查詢系統

## 📋 系統簡介

這是一個專為霂序皮拉提斯設計的 LINE Bot 自動化課程查詢系統，可以即時查詢 Gina、Rita、Lia 三位老師的可預約空堂時段。

### 主要功能
- ✅ 查詢可預約空堂時段（#1 指令）
- ✅ 自動篩選「即日起到下個月最後一天」的課程
- ✅ 美觀的 Flex Message 卡片式呈現
- ✅ 透過 ngrok 建立安全隧道連接 LINE Webhook

---

## 🚀 快速開始

### 系統需求
- Windows 作業系統
- Python 3.7 或更高版本
- 網路連線

### 安裝步驟

1. **安裝 Python 依賴**
   ```bash
   pip install -r requirements.txt
   ```

2. **啟動服務**
   - 雙擊執行 `Start.bat`
   - 等待兩個視窗開啟（LINE Bot 伺服器 + ngrok 隧道）

3. **設定 LINE Webhook**
   - 複製 ngrok 顯示的 HTTPS URL（例如：`https://xxxx.ngrok-free.app/callback`）
   - 前往 [LINE Developers Console](https://developers.line.biz/console/)
   - 在您的 Channel 設定中，將 Webhook URL 更新為上述網址
   - 確認「Use webhook」已開啟

4. **測試功能**
   - 掃描 LINE Bot QR Code 加入好友
   - 發送「#1」或「空堂」測試查詢功能

---

## 📱 使用說明

### 可用指令

| 指令 | 功能 | 說明 |
|------|------|------|
| `#1` | 查詢可預約空堂 | 顯示 Gina、Rita、Lia 三位老師的可預約時段 |
| `空堂` | 查詢可預約空堂 | 同 #1 |
| `查詢` | 查詢可預約空堂 | 同 #1 |
| `指令` | 顯示說明 | 顯示可用指令列表 |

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
01/28(三)：13:29

◆ Lia老師
01/19(一)：17:30
01/20(二)：17:30
...
```

---

## 🛠️ 技術架構

### 系統組成
- **MueSuPilatesBot.py** - 課程查詢核心模組
- **line_bot_server.py** - LINE Bot 伺服器（Flask）
- **line_bot_config.json** - LINE Bot 配置檔案
- **ngrok.exe** - 建立 HTTPS 隧道工具

### API 資訊
- **API 端點**: `https://ec.bookfastpos.com/api/search/searchEventList`
- **Brand ID**: `kBpErDy5Zx`
- **請求方法**: POST
- **回應格式**: JSON

### 老師 ID 對應表
| 老師姓名 | Teacher ID |
|---------|-----------|
| Gina | `ywn4bqwRDq` |
| Rita | `rmRD1Jv5y6` |
| Lia | `kB5dGLXRj3` |

### 課程狀態判斷
- **停課**: `scheduleStatus == "suspend"`
- **額滿**: `currentStudentAmt >= maxStudentAmt`
- **可預約**: `scheduleStatus == "normal"` 且有空位

---

## 📂 檔案結構

```
霂序官方LineBot/
├── Start.bat                  # 啟動腳本
├── StopAll.bat               # 停止腳本
├── MueSuPilatesBot.py        # 課程查詢模組
├── line_bot_server.py        # LINE Bot 伺服器
├── line_bot_config.json      # LINE Bot 配置
├── requirements.txt          # Python 依賴
├── ngrok.exe                 # ngrok 工具
├── README.md                 # 說明文件
└── todo.md                   # 開發任務清單
```

---

## ⚙️ 配置說明

### LINE Bot 配置 (line_bot_config.json)

```json
{
  "channel_access_token": "您的 Channel Access Token",
  "channel_secret": "您的 Channel Secret",
  "channel_id": "您的 Channel ID",
  "updated_at": "更新時間"
}
```

**取得方式：**
1. 前往 [LINE Developers Console](https://developers.line.biz/console/)
2. 選擇您的 Provider 和 Channel
3. 在「Messaging API」頁籤中找到：
   - Channel access token (long-lived)
   - Channel secret
   - Channel ID

---

## 🔧 常見問題

### Q1: 啟動後顯示「配置文件不存在」
**A**: 確認 `line_bot_config.json` 檔案存在，並且包含正確的 LINE Bot 配置資訊。

### Q2: ngrok 無法取得網址
**A**: 
- 確認網路連線正常
- 檢查防火牆是否阻擋 ngrok
- 等待 10-15 秒讓 ngrok 完全啟動

### Q3: LINE Bot 沒有回應
**A**:
- 確認 Webhook URL 設定正確
- 檢查 LINE Developers Console 中「Use webhook」已開啟
- 查看 LINE Bot 伺服器視窗是否有錯誤訊息
- 確認 ngrok 隧道正常運行

### Q4: 查詢結果顯示「目前沒有可預約的課程」
**A**:
- 確認網路連線正常
- 檢查 API 端點是否可訪問
- 可能真的沒有可預約的課程

### Q5: 如何停止服務？
**A**: 執行 `StopAll.bat` 或直接關閉兩個命令視窗。

---

## 📞 技術支援

如有任何問題或建議，請聯繫系統管理員。

---

## 📝 版本資訊

- **版本**: 1.0.0
- **更新日期**: 2026-01-12
- **開發者**: Manus AI
- **適用場館**: 霂序皮拉提斯

---

## 📄 授權

本系統僅供霂序皮拉提斯內部使用。
