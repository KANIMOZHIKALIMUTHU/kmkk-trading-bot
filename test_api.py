from bot.client import get_client

client = get_client()
print("Testing API connection...")
try:
    account = client.futures_account()
    print("✅ FUTURES API WORKS!")
    print("Balance:", account['totalWalletBalance'])
except Exception as e:
    print("❌ Error:", e)
