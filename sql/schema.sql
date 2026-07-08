DROP TABLE IF EXISTS transactions;

CREATE TABLE transactions (
    transaction_id UUID PRIMARY KEY,

    timestamp TIMESTAMP NOT NULL,

    user_id VARCHAR(20) NOT NULL,

    merchant_id VARCHAR(20) NOT NULL,

    merchant_category VARCHAR(50) NOT NULL,

    bank VARCHAR(50) NOT NULL,

    amount NUMERIC(10,2) NOT NULL,

    payment_status VARCHAR(20) NOT NULL,

    failure_reason VARCHAR(50),

    retry_count INTEGER NOT NULL,

    payment_duration_sec INTEGER NOT NULL,

    device_type VARCHAR(20) NOT NULL,

    network_type VARCHAR(20) NOT NULL,

    city VARCHAR(50) NOT NULL,

    app_version VARCHAR(20) NOT NULL
);