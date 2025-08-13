# kaggle_data.py
import kagglehub
from kagglehub import KaggleDatasetAdapter

def data():
    df = kagglehub.load_dataset(
        KaggleDatasetAdapter.PANDAS,
        "ankitverma2010/ecommerce-customer-churn-analysis-and-prediction",
        "E Commerce Dataset.xlsx",
        pandas_kwargs={"sheet_name": "E Comm"}
    )
    return df  # ✅ Now it returns the DataFrame