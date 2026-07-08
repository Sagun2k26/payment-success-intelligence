-- =====================================================
-- PAYMENTPULSE
-- Bank Performance Analysis
-- =====================================================

----------------------------------------------------------
-- 1. Total Transactions by Bank
----------------------------------------------------------

SELECT
    bank,
    COUNT(*) AS total_transactions
FROM transactions
GROUP BY bank
ORDER BY total_transactions DESC;


----------------------------------------------------------
-- 2. Payment Success Rate by Bank
----------------------------------------------------------

SELECT
    bank,

    COUNT(*) AS total_transactions,

    SUM(
        CASE
            WHEN payment_status='Success'
            THEN 1
            ELSE 0
        END
    ) AS successful_transactions,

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

GROUP BY bank

ORDER BY success_rate DESC;


----------------------------------------------------------
-- 3. Payment Failure Rate by Bank
----------------------------------------------------------

SELECT

    bank,

    ROUND(
        100.0 *
        SUM(
            CASE
                WHEN payment_status='Failed'
                THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS failure_rate

FROM transactions

GROUP BY bank

ORDER BY failure_rate DESC;


----------------------------------------------------------
-- 4. Most Common Failure Reason by Bank
----------------------------------------------------------

SELECT

    bank,

    failure_reason,

    COUNT(*) AS failures

FROM transactions

WHERE payment_status='Failed'

GROUP BY
    bank,
    failure_reason

ORDER BY
    bank,
    failures DESC;


----------------------------------------------------------
-- 5. Average Payment Duration by Bank
----------------------------------------------------------

SELECT

    bank,

    ROUND(
        AVG(payment_duration_sec),
        2
    ) AS avg_payment_duration

FROM transactions

GROUP BY bank

ORDER BY avg_payment_duration DESC;


----------------------------------------------------------
-- 6. Total Failed Transaction Amount by Bank
----------------------------------------------------------

SELECT

    bank,

    ROUND(
        SUM(amount),
        2
    ) AS failed_payment_value

FROM transactions

WHERE payment_status='Failed'

GROUP BY bank

ORDER BY failed_payment_value DESC;


----------------------------------------------------------
-- 7. Retry Rate by Bank
----------------------------------------------------------

SELECT

    bank,

    ROUND(
        100.0 *
        SUM(
            CASE
                WHEN retry_count > 0
                THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS retry_rate

FROM transactions

GROUP BY bank

ORDER BY retry_rate DESC;