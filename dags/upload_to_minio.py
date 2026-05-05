import os
import boto3

def upload(local_path, s3_path):
    s3 = boto3.client(
        "s3",
        endpoint_url="http://minio:9000",
        aws_access_key_id="admin",
        aws_secret_access_key="password123"
    )

    bucket_name = "news-data"

    s3.upload_file(local_path, bucket_name, s3_path)


def upload_gold():
    print("🚀 Uploading GOLD layer...")

    files = [
        {"local": "data_lake/gold/articles_with_category.csv",
         "remote": "gold/articles_with_category.csv"},
        {"local": "data_lake/gold/categories_stats.csv",
         "remote": "gold/categories_stats.csv"},
        {"local": "data_lake/gold/sources_stats.csv",
         "remote": "gold/sources_stats.csv"},
    ]

    for f in files:
        if os.path.exists(f["local"]):
            upload(f["local"], f["remote"])
            print("✅ Uploaded:", f["remote"])
        else:
            print("❌ Missing file:", f["local"])