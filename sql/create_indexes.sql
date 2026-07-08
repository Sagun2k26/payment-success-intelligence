CREATE INDEX idx_bank
ON transactions(bank);

CREATE INDEX idx_status
ON transactions(payment_status);

CREATE INDEX idx_timestamp
ON transactions(timestamp);

CREATE INDEX idx_category
ON transactions(merchant_category);

CREATE INDEX idx_city
ON transactions(city);

CREATE INDEX idx_amount
ON transactions(amount);