import pandas as pd
import numpy as np
import random
import time
from datetime import datetime
import os


# Reference column names (from original e-comm dataset)
original_columns = [
    "CustomerID", "Churn", "Tenure", "PreferredLoginDevice", "CityTier",
    "WarehouseToHome", "PreferredPaymentMode", "Gender", "HourSpendOnApp",
    "NumberOfDeviceRegistered", "PreferedOrderCat", "SatisfactionScore",
    "MaritalStatus", "NumberOfAddress", "Complain",
    "OrderAmountHikeFromlastYear", "CouponUsed", "OrderCount",
    "DaySinceLastOrder", "CashbackAmount"
]

# Reference values for categorical fields
preferred_devices = ["Mobile", "Tablet", "Desktop", "Phone"]
payment_modes = ["Credit Card", "Debit Card", "NetBanking", "UPI", "Wallet"]
genders = ["Male", "Female"]
order_categories = ["Electronics", "Clothing", "Home Appliances", "Books", "Sports"]
marital_statuses = ["Single", "Married"]

def generate_random_row():
    """Generate a single random row matching the original dataset structure."""
    return {
        "CustomerID": random.randint(10000, 99999),
        "Churn": random.choice([0, 1]),
        "Tenure": round(random.uniform(0, 10), 1),
        "PreferredLoginDevice": random.choice(preferred_devices),
        "CityTier": random.choice([1, 2, 3]),
        "WarehouseToHome": random.randint(1, 40),
        "PreferredPaymentMode": random.choice(payment_modes),
        "Gender": random.choice(genders),
        "HourSpendOnApp": round(random.uniform(1, 5), 1),
        "NumberOfDeviceRegistered": random.randint(1, 6),
        "PreferedOrderCat": random.choice(order_categories),
        "SatisfactionScore": random.randint(1, 5),
        "MaritalStatus": random.choice(marital_statuses),
        "NumberOfAddress": random.randint(1, 10),
        "Complain": random.choice([0, 1]),
        "OrderAmountHikeFromlastYear": round(random.uniform(5, 30), 1),
        "CouponUsed": random.randint(0, 3),
        "OrderCount": random.randint(1, 5),
        "DaySinceLastOrder": random.randint(0, 10),
        "CashbackAmount": round(random.uniform(50, 300), 2)
    }

def create_files_with_interval(interval_seconds=60, total_files=5):
    """
    Creates a new Excel file every interval with ~100 random rows.
    interval_seconds: seconds between files
    total_files: total number of files to generate
    """
    for i in range(total_files):
        # Generate 100 random rows
        df_batch = pd.DataFrame([generate_random_row() for _ in range(100)], columns=original_columns)

        # Create timestamped filename
       
       
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"/DMML/web_logs/Web_log_{timestamp}.csv"

        # Save file
        df_batch.to_csv(filename, index=False)
        print(f"[{datetime.now()}] File created: {filename}")

        # Wait before generating the next file
        if i < total_files - 1:
            time.sleep(interval_seconds)

# Example: create 5 files, 100 rows each, 1 minute apart
create_files_with_interval(interval_seconds=60, total_files=1)
