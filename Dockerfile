FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install pandas requests beautifulsoup4 streamlit boto3 apache-airflow

EXPOSE 8501

CMD ["streamlit", "run", "dashboard.py"]