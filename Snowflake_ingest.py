import pandas as pd
import logging
from datetime import datetime
import time
import schedule
from kaggle_data import data
import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas
from web_logs_data import web_data

# --- Snowflake Connection ---
def connect_to_snowflake():
    conn = snowflake.connector.connect(
        user="YashGangodkar",
        password="Yash@123456789",
        account="ICMPOJH-CC84141",
        warehouse="Cust_warehouse",
        role="SYSADMIN"
    )
    cur = conn.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS Cust_data")
    cur.execute("USE DATABASE Cust_data")
    cur.execute("CREATE SCHEMA IF NOT EXISTS PUBLIC")
    cur.execute("USE SCHEMA PUBLIC")
    cur.close()
    return conn

# Connect once at script start
conn = connect_to_snowflake()

# --- Logging Setup ---
LOG_FILE = 'ingestion.log'
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

# --- ETL Functions ---
def ingest_crm_data():
    logging.info("Starting CRM data ingestion...")
    try:
        dfc = data()
        success, nchunks, nrows, _ = write_pandas(
            conn,
            dfc,
            table_name="CRM",
            auto_create_table=True
        )
        logging.info(f"CRM ingestion successful: {len(dfc)} records loaded into Snowflake table 'CRM'.")
    except Exception as e:
        logging.error(f"Error ingesting CRM data: {e}")

def ingest_web_logs_data():
    logging.info("Starting Web Logs data ingestion...")
    try:
        dfw = web_data()  # will now prompt user if mode not given
        if dfw is None:
            logging.warning("No Web Logs data to ingest.")
            return
        
        success, nchunks, nrows, _ = write_pandas(
            conn,
            dfw,
            table_name="WEB_LOGS",
            auto_create_table=True
        )
        logging.info(f"Web Logs ingestion successful: {len(dfw)} records loaded into Snowflake table 'WEB_LOGS'.")
    except Exception as e:
        logging.error(f"Error ingesting Web Logs data: {e}")

# --- Scheduled Workflow ---
def run_etl():
    path = '/DMML/web_logs.xlsx'
    logging.info("=== Running Scheduled ETL ===")
    ingest_crm_data()
    ingest_web_logs_data()  # replace with your actual file path
    logging.info("=== ETL Run Complete ===")

# Schedule to run every 60 minutes
# schedule.every().day.at("02:00").do(run_etl)


if __name__ == "__main__":
    logging.info("=== ETL Scheduler Started ===")
    run_etl()  # run immediately at start
    '''while True:
        schedule.run_pending()
        time.sleep(1)'''