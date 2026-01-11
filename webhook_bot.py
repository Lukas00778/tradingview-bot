from flask import Flask, request
from binance.client import Client
import os

app = Flask(__name__)

# ===== Binance API keys =====
API_KEY = os.environ.get("BINANCE_API_KEY")
API_SECRET = os.environ.get("BINANCE_API_SECRET")

client = Client(API_KEY, API_SECRET, testnet=True)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    if not data or 'message' not in data:
        return {"error": "no message received"}, 400

    signal = data['message']
    symbol = "BTCUSDT"
    quantity = 0.001

    try:
        if signal == "BUY":
            client.futures_create_order(
                symbol=symbol, side="BUY", type="MARKET", quantity=quantity
            )
        elif signal == "SELL":
            client.futures_create_order(
                symbol=symbol, side="SELL", type="MARKET", quantity=quantity
            )
        elif signal == "EXIT_LONG":
            client.futures_create_order(
                symbol=symbol, side="SELL", type="MARKET", quantity=quantity
            )
        elif signal == "EXIT_SHORT":
            client.futures_create_order(
                symbol=symbol, side="BUY", type="MARKET", quantity=quantity
            )
        else:
            return {"status": "unknown signal"}, 400

        print("Executed:", signal)
        return {"status": "success"}, 200

    except Exception as e:
        print("Error:", e)
        return {"error": str(e)}, 500

# ===== Edit for Railway/cloud deployment =====
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # use Railway's dynamic port
    app.run(host="0.0.0.0", port=port)        # listen on all interfaces
