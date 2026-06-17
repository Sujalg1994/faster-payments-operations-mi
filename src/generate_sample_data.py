from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd


np.random.seed(42)
out = Path("data/raw")
out.mkdir(parents=True, exist_ok=True)

channels = ["Mobile", "Online", "Branch", "API", "Telephone"]
payment_types = ["Customer transfer", "Standing order", "Bill payment", "Business payment"]
exception_reasons = ["None", "Sanctions screening", "Insufficient funds", "Sort code validation", "Beneficiary name mismatch", "Technical retry", "Fraud review"]

rows = []
start = datetime(2026, 1, 1)
for i in range(1, 12001):
    channel = str(np.random.choice(channels, p=[0.42, 0.30, 0.06, 0.17, 0.05]))
    payment_type = str(np.random.choice(payment_types, p=[0.54, 0.16, 0.18, 0.12]))
    initiated = start + timedelta(days=int(np.random.randint(0, 60)), hours=int(np.random.randint(0, 24)), minutes=int(np.random.randint(0, 60)))
    amount = round(float(np.random.lognormal(mean=5.1, sigma=1.0)), 2)
    if np.random.random() < 0.05:
        amount = round(amount + np.random.choice([1000, 2500, 5000, 10000]), 2)

    exception_probability = (
        0.035
        + (channel == "Branch") * 0.035
        + (channel == "API") * 0.020
        + (amount > 2500) * 0.030
        + (payment_type == "Business payment") * 0.025
    )
    exception_flag = int(np.random.random() < exception_probability)
    if exception_flag:
        reason = str(np.random.choice(exception_reasons[1:], p=[0.18, 0.20, 0.13, 0.20, 0.17, 0.12]))
    else:
        reason = "None"

    base_seconds = np.random.lognormal(mean=3.15, sigma=0.55)
    exception_delay = {
        "None": 0,
        "Sanctions screening": 165,
        "Insufficient funds": 95,
        "Sort code validation": 70,
        "Beneficiary name mismatch": 140,
        "Technical retry": 210,
        "Fraud review": 260,
    }[reason]
    channel_delay = {"Mobile": 0, "Online": 12, "Branch": 45, "API": 25, "Telephone": 55}[channel]
    processing_seconds = int(base_seconds + exception_delay + channel_delay + np.random.gamma(1.5, 10))
    sla_target_seconds = 120
    status = "Completed"
    if exception_flag and reason in ["Insufficient funds", "Sort code validation"] and np.random.random() < 0.35:
        status = "Failed"
    elif exception_flag and np.random.random() < 0.08:
        status = "Reworked"

    rows.append(
        {
            "payment_id": f"FP{i:07d}",
            "initiated_datetime": initiated,
            "payment_channel": channel,
            "payment_type": payment_type,
            "amount": amount,
            "sla_target_seconds": sla_target_seconds,
            "processing_seconds": processing_seconds,
            "exception_flag": exception_flag,
            "exception_reason": reason,
            "payment_status": status,
            "rework_flag": int(status == "Reworked"),
            "failed_flag": int(status == "Failed"),
        }
    )

pd.DataFrame(rows).to_csv(out / "payment_events.csv", index=False)
print("Created data/raw/payment_events.csv")
