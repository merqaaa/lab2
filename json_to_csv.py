"""Крок 2. Конвертація JSON-файлів з курсами у єдиний CSV."""
import json
import pandas as pd

frames = []
for code in ("usd", "eur"):
    with open(f"rates_{code}_2022.json", encoding="utf-8") as f:
        df = pd.DataFrame(json.load(f))
    df["date"] = pd.to_datetime(df["exchangedate"], format="%d.%m.%Y")
    frames.append(df[["date", "rate"]].rename(columns={"rate": code.upper()}))

result = frames[0].merge(frames[1], on="date", how="outer").sort_values("date")
result.to_csv("rates_2022.csv", index=False, date_format="%Y-%m-%d")
print(result.head())
print("Рядків:", len(result), "-> rates_2022.csv")
