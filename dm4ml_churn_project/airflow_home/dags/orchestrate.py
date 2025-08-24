from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from airflow.operators.python import ExternalPythonOperator
from airflow.providers.papermill.operators.papermill import PapermillOperator
from datetime import datetime

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2024, 6, 1),
    'retries': 1,
}

with DAG(
    dag_id='telco_churn_etl',
    default_args=default_args,
    schedule_interval=None,
    catchup=False,
    description='Sequential ETL pipeline for Telco Churn project',
) as dag:

    ingest_hf = BashOperator(
        task_id='ingest_hf',
        bash_command='python src/ingest_hf.py'
    )

    ingest_kaggle = BashOperator(
        task_id='ingest_kaggle',
        bash_command='python src/ingest_kaggle.py'
    )

    raw_processing = BashOperator(
        task_id='raw_processing',
        bash_command='python src/raw_processing.py'
    )

    validate_data = BashOperator(
        task_id='validate_data',
        bash_command='python src/validate_data.py'
    )

    run_notebook = PapermillOperator(
        task_id='run_notebook',
        input_nb='src/Telco_Churn_End_toEnd.ipynb',
        output_nb='src/Telco_Churn_End_toEnd_output.ipynb',
        parameters={}
    )

    ingest_hf >> ingest_kaggle >> raw_processing >> validate_data >> run_notebook