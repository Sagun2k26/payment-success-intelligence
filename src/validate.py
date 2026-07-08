import pandas as pd


def validate_dataset(df):
    """
    Run data quality checks on the generated dataset.
    """

    print("=" * 50)
    print("Running Data Validation")
    print("=" * 50)

    # Total rows
    print(f"Total Transactions: {len(df):,}")

    # Missing values
    print("\nMissing Values")
    print(df.isnull().sum())

    # Duplicate transaction IDs
    duplicate_count = df["transaction_id"].duplicated().sum()
    print(f"\nDuplicate Transaction IDs: {duplicate_count}")

    # Negative amounts
    negative_amounts = (df["amount"] <= 0).sum()
    print(f"Negative Amounts: {negative_amounts}")

    # Invalid payment status
    valid_status = ["Success", "Failed"]

    invalid_status = (~df["payment_status"].isin(valid_status)).sum()

    print(f"Invalid Payment Status: {invalid_status}")

    # Successful payments shouldn't have a failure reason
    invalid_success = (
        (df["payment_status"] == "Success")
        &
        (df["failure_reason"].notna())
    ).sum()

    print(
        f"Success Transactions with Failure Reason: {invalid_success}"
    )

    # Failed payments should have a failure reason
    invalid_failed = (
        (df["payment_status"] == "Failed")
        &
        (df["failure_reason"].isna())
    ).sum()

    print(
        f"Failed Transactions without Failure Reason: {invalid_failed}"
    )

    print("\nValidation Complete ✅")