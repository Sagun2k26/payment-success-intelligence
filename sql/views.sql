CREATE OR REPLACE VIEW payment_summary AS

SELECT

COUNT(*) total_transactions,

SUM(
    CASE
        WHEN payment_status='Success'
        THEN 1
        ELSE 0
    END
) successful_transactions,

SUM(
    CASE
        WHEN payment_status='Failed'
        THEN 1
        ELSE 0
    END
) failed_transactions

FROM transactions;