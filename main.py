import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from config import API_KEY, API_SECRET, BASE_URL

headers = {
    "X-MBX-APIKEY": API_KEY
}

def sign(params):
    query = urlencode(params)
    signature = hmac.new(
        API_SECRET.encode(),
        query.encode(),
        hashlib.sha256
    ).hexdigest()
    return query + "&signature=" + signature

def place_market_order(symbol, side, quantity):
    endpoint = "/v1/order"
    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity,
        "timestamp": int(time.time() * 1000)
    }

    query = sign(params)
    url = BASE_URL + endpoint + "?" + query

    response = requests.post(url, headers=headers)
    return response.json()

print("=== Binance Trading Bot ===")

symbol = input("Enter Symbol: ").upper()
side = input("BUY/SELL: ").upper()
qty = input("Quantity: ")

result = place_market_order(symbol, side, qty)
print(result)