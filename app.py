from flask import Flask, request
import requests

app = Flask(__name__)

BOT_TOKEN = "8459986697:AAFi4tc-DmG-6pi2Xm1Owj3oCfcHJ4oSnp4"
CHAT_ID = "8540309210"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    symbol = data.get("symbol", "N/A")
    timeframe = data.get("timeframe", "N/A")
    signal = data.get("signal", "Alert")
    price = data.get("price", "N/A")

    message = f"""
TradingView Alert
Symbol: {symbol}
Timeframe: {timeframe}
Signal: {signal}
Price: {price}
"""

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    requests.post(url, json=payload)
    return "ok"

if __name__ == "__main__":
    app.run()
