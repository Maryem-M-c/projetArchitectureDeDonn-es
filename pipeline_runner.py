import os
import subprocess

print("🚀 STARTING NEWS PIPELINE...\n")

# 1. INGESTION
print("📥 INGESTION...")
subprocess.run(["python", "dags/ingestion.py"], check=True)

# 2. SILVER
print("🧼 SILVER CLEANING...")
subprocess.run(["python", "dags/silver.py"], check=True)

# 3. GOLD
print("📊 GOLD AGGREGATION...")
subprocess.run(["python", "dags/gold.py"], check=True)

# 4. UPLOAD MINIO
print("☁️ UPLOAD TO MINIO...")
subprocess.run(["python", "dags/upload_to_minio.py"], check=True)

print("\n🎉 PIPELINE COMPLETED SUCCESSFULLY!")