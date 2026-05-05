from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from ingestion import scrape_news, save_to_lake
from silver import run_silver
from gold import run_gold
from upload_to_minio import upload_gold


from data_warehouse import run_data_warehouse



default_args = {
    "owner": "airflow",
    "start_date": datetime(2024, 1, 1),
    "retries": 1
}

with DAG(
    dag_id="news_pipeline",
    default_args=default_args,
    schedule=None,
    catchup=False
) as dag:

    def ingestion_task():
        data = scrape_news()
        save_to_lake(data)

    ingestion = PythonOperator(
        task_id="ingestion",
        python_callable=ingestion_task
    )

    silver = PythonOperator(
        task_id="silver",
        python_callable=run_silver
    )

    gold = PythonOperator(
        task_id="gold",
        python_callable=run_gold
    )


     # ---------------- DWH ----------------
    data_warehouse = PythonOperator(
        task_id="data_warehouse",
        python_callable=run_data_warehouse
    )
    upload = PythonOperator(
        task_id="upload",
        python_callable=upload_gold
    )

    #ingestion >> silver >> gold >> upload
    ingestion >> silver >> gold >> data_warehouse >> upload