"""Крок 3. Вивантаження CSV (та JSON) на S3."""
import sys
import boto3
from botocore.exceptions import ClientError

BUCKET = "kramskoy-sitk-lab2"
FILES = {"rates_2022.csv": "csv/rates_2022.csv",
         "rates_usd_2022.json": "json/rates_usd_2022.json",
         "rates_eur_2022.json": "json/rates_eur_2022.json"}

s3 = boto3.client("s3")
try:
    for local, key in FILES.items():
        s3.upload_file(local, BUCKET, key)
        print(f"Завантажено {local} -> s3://{BUCKET}/{key}")
except ClientError as e:
    sys.exit(f"Помилка S3: {e}")
