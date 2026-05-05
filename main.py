import requests
from config_example import BOT_TOKEN, CHAT_ID, TARGET_PRICE


def get_bitcoin_price():
    url = "https://api.coingecko.com/api/v3/simple/price"

    params = {
        "ids": "bitcoin",
        "vs_currencies": "usd"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        price = data["bitcoin"]["usd"]

        return price

    except requests.exceptions.RequestException as error:
        print("Error getting price:", error)
        return None


def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    try:
        response = requests.post(url, data=payload, timeout=10)
        response.raise_for_status()
        print("Telegram message sent successfully")

    except requests.exceptions.RequestException as error:
        print("Error sending Telegram message:", error)


def main():
    price = get_bitcoin_price()

    if price is None:
        send_telegram_message("Cannot get Bitcoin price right now.")
        return

    print(f"Current BTC Price: ${price}")

    if price >= TARGET_PRICE:
        message = f"BTC Alert 🚀\nCurrent Price: ${price}\nTarget Price: ${TARGET_PRICE}"
    else:
        message = f"BTC Price Update\nCurrent Price: ${price}\nTarget Price: ${TARGET_PRICE}"

    send_telegram_message(message)


if __name__ == "__main__":
    main()