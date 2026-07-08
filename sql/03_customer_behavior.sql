-- =====================================================
-- PAYMENTPULSE
-- Customer Behavior Analysis
-- =====================================================

----------------------------------------------------------
-- 1. Device-wise Payment Success Rate
----------------------------------------------------------

SELECT
    device_type,
    COUNT(*) AS total_transactions,
    ROUND(
        100.0 *
        SUM(CASE WHEN payment_status='Success' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS success_rate
FROM transactions
GROUP BY device_type
ORDER BY success_rate DESC;


----------------------------------------------------------
-- 2. Network-wise Payment Success Rate
----------------------------------------------------------

SELECT
    network_type,
    COUNT(*) AS total_transactions,
    ROUND(
        100.0 *
        SUM(CASE WHEN payment_status='Success' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS success_rate
FROM transactions
GROUP BY network_type
ORDER BY success_rate DESC;


----------------------------------------------------------
-- 3. App Version Performance
----------------------------------------------------------

SELECT
    app_version,
    COUNT(*) AS total_transactions,
    ROUND(
        100.0 *
        SUM(CASE WHEN payment_status='Success' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS success_rate
FROM transactions
GROUP BY app_version
ORDER BY app_version;


----------------------------------------------------------
-- 4. Retry Distribution
----------------------------------------------------------

SELECT
    retry_count,
    COUNT(*) AS transactions
FROM transactions
GROUP BY retry_count
ORDER BY retry_count;


----------------------------------------------------------
-- 5. Failure Reason Distribution
----------------------------------------------------------

SELECT
    failure_reason,
    COUNT(*) AS failures
FROM transactions
WHERE payment_status='Failed'
GROUP BY failure_reason
ORDER BY failures DESC;


----------------------------------------------------------
-- 6. Average Transaction Amount by Payment Status
----------------------------------------------------------

SELECT
    payment_status,
    ROUND(AVG(amount),2) AS avg_amount
FROM transactions
GROUP BY payment_status;


----------------------------------------------------------
-- 7. Average Payment Duration by Payment Status
----------------------------------------------------------

SELECT
    payment_status,
    ROUND(AVG(payment_duration_sec),2) AS avg_duration
FROM transactions
GROUP BY payment_status;


----------------------------------------------------------
-- 8. High Value Transaction Success Rate
----------------------------------------------------------

SELECT
    CASE
        WHEN amount <= 500 THEN 'Small'
        WHEN amount <= 2000 THEN 'Medium'
        WHEN amount <= 10000 THEN 'Large'
        ELSE 'High Value'
    END AS transaction_bucket,

    COUNT(*) AS total_transactions,

    ROUND(
        100.0 *
        SUM(
            CASE
                WHEN payment_status='Success'
                THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS success_rate

FROM transactions

GROUP BY transaction_bucket

ORDER BY
    MIN(amount);