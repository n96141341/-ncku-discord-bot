from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import requests

# Discord Webhook URL
WEBHOOK_URL = "https://discord.com/api/webhooks/1421812606192324609/zjcAv29Lf6_6WUYLbHP_YfxQIBsZZ9e5QFcTIyLFETURRORM4vm_DfCy3Ep11Pgn3tna"

# 成大工科系首頁網址
URL = "https://www.es.ncku.edu.tw/esncku/zh/"

# 設定 Chrome 為無頭模式（背景執行）
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")

# 建立 WebDriver（請確認 chromedriver.exe 已安裝並在路徑中）
driver = webdriver.Chrome(options=chrome_options)

# 儲存上次的公告內容
last_announcements = None

def send_discord_message(message):
    """發送訊息到 Discord Webhook"""
    data = {"content": message}
    requests.post(WEBHOOK_URL, json=data)

def get_announcements():
    """抓取最新公告區塊的文字內容"""
    driver.get(URL)
    time.sleep(3)  # 等待 JavaScript 載入
    try:
        news_items = driver.find_elements(By.CSS_SELECTOR, ".news-list li")
        return [item.text for item in news_items]
    except Exception as e:
        print(f"⚠️ 抓取公告失敗：{e}")
        return []
    

# 啟動時立即發送測試通知
send_discord_message("✅ 成大工科系公告監控程式已啟動！")


# 主迴圈：每 60 秒檢查一次
while True:
    current_announcements = get_announcements()
    if current_announcements:
        if last_announcements and current_announcements != last_announcements:
            send_discord_message("🔔 成大工科系最新公告有更新！")
        last_announcements = current_announcements
    time.sleep(60)
