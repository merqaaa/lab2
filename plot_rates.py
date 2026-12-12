"""Кроки 4-6. Читання CSV з S3, побудова графіка та збереження його на S3.
Ті самі команди використані в Jupyter notebook."""
import io
import boto3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BUCKET = "kramskoy-sitk-lab2"
s3 = boto3.client("s3")

obj = s3.get_object(Bucket=BUCKET, Key="csv/rates_2022.csv")
df = pd.read_csv(io.BytesIO(obj["Body"].read()), parse_dates=["date"])

fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(df["date"], df["USD"], label="USD", color="tab:blue")
ax.plot(df["date"], df["EUR"], label="EUR", color="tab:orange")
ax.set_title("Офіційний курс гривні до USD та EUR у 2022 році (НБУ)")
ax.set_xlabel("Дата")
ax.set_ylabel("Грн за 1 одиницю валюти")
ax.grid(True, alpha=.3)
ax.legend()
fig.autofmt_xdate()
fig.tight_layout()
fig.savefig("rates_2022.png", dpi=150)

s3.upload_file("rates_2022.png", BUCKET, "plots/rates_2022.png",
               ExtraArgs={"ContentType": "image/png"})
print("Графік збережено на s3://%s/plots/rates_2022.png" % BUCKET)
