"""Крок 1. Отримання курсу гривні (USD, EUR) за 2022 рік з API НБУ у форматі JSON."""
import json
import requests

URL = "https://bank.gov.ua/NBU_Exchange/exchange_site"
START, END = "20220101", "20221231"

for code in ("usd", "eur"):
    params = {"start": START, "end": END, "valcode": code,
              "sort": "exchangedate", "order": "asc", "json": ""}
    r = requests.get(URL, params=params, timeout=30)
    r.raise_for_status()
    data = r.json()
    with open(f"rates_{code}_2022.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{code.upper()}: отримано {len(data)} записів -> rates_{code}_2022.json")
