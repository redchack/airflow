import datetime

import pendulum

from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator


with DAG(
    dag_id="dags_bash_operrator",# .py이름과 동일지정하기
    schedule="0 0 * * *",# 분시일월요일, 여기서는 매일 0시0분에 작동
    start_date=pendulum.datetime(2023, 3, 1, tz="Asia/Seoul"),
    catchup=False
) as dag:
    bash_t1 = BashOperator(
        task_id="bash_t1",# BashOperator이름과 동일이름지정하기
        bash_command="echo whoami",
    )

    bash_t2 = BashOperator(
        task_id="bash_t2",
        bash_command="echo $HOSTNAME",
    )

    # bash_t3 = BashOperator(
    #     task_id="bash_t3",
    #     bash_command="echo $ㄴHOSTNAME; echo good",
    # )

    # bash_t4 = BashOperator(
    #     task_id="bash_t4",
    #     bash_command="echo $HOSTNAME; echo good",
    # )

    bash_t1 >> bash_t2 