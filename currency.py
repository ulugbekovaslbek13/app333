# pip install requests
import requests

print("💰 Real vaqtdagi Valyuta Kursi (USD -> UZS)")
try:
    res = requests.get("https://cbu.uz/uz/arkhiv-kursov-valyut/json/").json()
    for v in res:
        if v['Ccy'] == 'USD':
            print(f"💵 1 Dollar = {v['Rate']} so'm")
            print(f"📅 Yangilangan vaqt: {v['Date']}")
except Exception as e:
    print(f"❌ Kursni olib bo'lmadi: {e}")