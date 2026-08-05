from datetime import datetime

from airflow import DAG

from airflow.operators.empty import EmptyOperator

from airflow.providers.databricks.operators.databricks import DatabricksRunNowOperator


default_args = {

    "owner": "Siri",

    "depends_on_past": False,

    "retries": 1

}


with DAG(

    dag_id="ecommerce_lakehouse_pipeline",

    default_args=default_args,

    start_date=datetime(2025,1,1),

    schedule="@daily",

    catchup=False,

    tags=["Databricks","PySpark","Delta","ETL"]

) as dag:


    start = EmptyOperator(

        task_id="start"

    )


    bronze = DatabricksRunNowOperator(

        task_id="bronze_layer",

        databricks_conn_id="databricks_default",

        job_id=1

    )


    silver = DatabricksRunNowOperator(

        task_id="silver_layer",

        databricks_conn_id="databricks_default",

        job_id=2

    )


    gold = DatabricksRunNowOperator(

        task_id="gold_layer",

        databricks_conn_id="databricks_default",

        job_id=3

    )


    kpi = DatabricksRunNowOperator(

        task_id="business_kpis",

        databricks_conn_id="databricks_default",

        job_id=4

    )


    sql = DatabricksRunNowOperator(

        task_id="sql_analytics",

        databricks_conn_id="databricks_default",

        job_id=5

    )


    end = EmptyOperator(

        task_id="end"

    )


    start >> bronze >> silver >> gold >> kpi >> sql >> end