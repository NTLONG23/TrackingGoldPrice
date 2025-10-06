import requests
from bs4 import BeautifulSoup
import time
import json

# ==== CẤU HÌNH ====
BOT_TOKEN = "8109170319:AAGZYIQiIWO-67qu1NLWqC2aRxKvdXt4OOw"
CHAT_ID = "6671162909"
CHECK_INTERVAL = 600  # 10 phút

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})

def get_gold_prices():
    url = "https://baotinmanhhai.vn/gia-vang-hom-nay"
    res = requests.get(url, timeout=15)
    soup = BeautifulSoup(res.text, "html.parser")

    prices = {}
    table = soup.find("table")
    if not table:
        return prices

    rows = table.find_all("tr")[1:]
    for row in rows:
        cols = [c.get_text(strip=True) for c in row.find_all("td")]
        if len(cols) >= 3:
            name, buy, sell = cols[0], cols[1], cols[2]
            prices[name] = {"mua": buy, "ban": sell}
    return prices

def main():
    print("🔔 Đang chạy bot theo dõi giá vàng...")
    last_prices = {}

    while True:
        try:
            current_prices = get_gold_prices()
            if not current_prices:
                print("⚠️ Không lấy được dữ liệu!")
            else:
                if last_prices and current_prices != last_prices:
                    text = "🏅 GIÁ VÀNG CẬP NHẬT:\n"
                    for k, v in current_prices.items():
                        text += f"{k}: Mua {v['mua']} | Bán {v['ban']}\n"
                    send_message(text)
                    print("Đã gửi thông báo cập nhật giá vàng!")
                last_prices = current_prices
        except Exception as e:
            print("Lỗi:", e)

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
