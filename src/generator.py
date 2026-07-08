from src.validate import validate_dataset
from datetime import datetime, timedelta
import random
import uuid
import os

import numpy as np
import pandas as pd
from faker import Faker

from src import config

fake = Faker()

random.seed(42)
np.random.seed(42)
Faker.seed(42)

def random_timestamp():
    start = datetime.strptime(config.START_DATE, "%Y-%m-%d")
    end = datetime.strptime(config.END_DATE, "%Y-%m-%d")

    delta = end - start

    random_second = random.randint(
        0,
        int(delta.total_seconds())
    )

    return start + timedelta(seconds=random_second)

def generate_amount():

    bucket = random.choices(
        population=["small", "medium", "large", "high"],
        weights=[55, 25, 15, 5]
    )[0]

    if bucket == "small":
        return random.randint(10, 500)

    if bucket == "medium":
        return random.randint(501, 2000)

    if bucket == "large":
        return random.randint(2001, 10000)

    return random.randint(10001, 50000)

def payment_success_probability(bank, amount, hour):

    probability = config.BANKS[bank]

    if amount > 10000:
        probability -= 0.010

    if 19 <= hour <= 22:
        probability -= 0.006

    if 9 <= hour <= 11:
        probability -= 0.004

    return max(0.0, min(probability, 1.0))

def failure_reason():

    return random.choices(
        config.FAILURE_REASONS,
        weights=[35,20,15,15,10,5]
    )[0]

def retry_count(reason):

    if reason == "Bank Timeout":
        return random.choice([1,1,2,2,3])

    if reason == "NPCI Timeout":
        return random.choice([1,2])

    if reason == "Technical Error":
        return random.choice([1,1,2])

    return 0

def generate_transaction():
    """
    Generate a single synthetic UPI transaction.
    """

    transaction_time = random_timestamp()

    bank = random.choice(list(config.BANKS.keys()))

    merchant_category = random.choice(config.MERCHANT_CATEGORIES)

    amount = generate_amount()

    probability = payment_success_probability(
        bank,
        amount,
        transaction_time.hour
    )

    success = random.random() < probability

    payment_status = "Success" if success else "Failed"

    reason = None
    retries = 0

    if not success:
        reason = failure_reason()
        retries = retry_count(reason)

    if success:
        payment_duration = random.randint(2, 8)
    else:
        payment_duration = random.randint(8, 25)

    transaction = {
        "transaction_id": str(uuid.uuid4()),
        "timestamp": transaction_time,
        "user_id": f"USR{random.randint(10000,99999)}",
        "merchant_id": f"MER{random.randint(1000,9999)}",
        "merchant_category": merchant_category,
        "bank": bank,
        "amount": amount,
        "payment_status": payment_status,
        "failure_reason": reason,
        "retry_count": retries,
        "payment_duration_sec": payment_duration,
        "device_type": random.choice(config.DEVICE_TYPES),
        "network_type": random.choice(config.NETWORK_TYPES),
        "city": random.choice(config.CITIES),
        "app_version": random.choice(config.APP_VERSIONS),
    }

    return transaction

def generate_dataset():

    transactions = []

    for _ in range(config.NUM_TRANSACTIONS):
        transactions.append(generate_transaction())

    return pd.DataFrame(transactions)

def save_dataset(df):
    os.makedirs("data/raw", exist_ok=True)

    output_path = "data/raw/upi_transactions.csv"

    df.to_csv(output_path, index=False)

    print(f"Generated {len(df)} transactions.")
    print(f"Dataset saved to {output_path}")


def main():
    df = generate_dataset()

    validate_dataset(df)

    save_dataset(df)

    print("\nSample Transactions:\n")
    print(df.head())