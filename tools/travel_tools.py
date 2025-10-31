import requests

def fetch_countries():
    url = "https://restcountries.com/v3.1/all?fields=name,capital,region,population"
    try:
        response = requests.get(url)
        data = response.json()
        return [c["name"]["common"] for c in data]
    except Exception:
        return ["Singapore", "Japan", "Thailand"]  # fallback

def fetch_sample_flights():
    return [
        {"flight": "SQ123", "from": "Singapore", "to": "Tokyo", "price": 450},
        {"flight": "ANA456", "from": "Singapore", "to": "Osaka", "price": 430},
    ]
