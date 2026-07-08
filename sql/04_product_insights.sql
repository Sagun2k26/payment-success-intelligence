-- =====================================================
-- PAYMENTPULSE
-- Product Insights
-- =====================================================

----------------------------------------------------------
-- 1. Peak Hour Traffic
----------------------------------------------------------

SELECT

    EXTRACT(HOUR FROM timestamp) AS hour,

    COUNT(*) AS total_transactions

FROM transactions

GROUP BY hour

ORDER BY hour;


----------------------------------------------------------
-- 2. Peak Hour Success Rate
----------------------------------------------------------

SELECT

    EXTRACT(HOUR FROM timestamp) AS hour,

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

GROUP BY hour

ORDER BY hour;


----------------------------------------------------------
-- 3. Merchant Category Performance
----------------------------------------------------------

SELECT

    merchant_category,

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

GROUP BY merchant_category

ORDER BY success_rate ASC;


----------------------------------------------------------
-- 4. Cities with Highest Failure Rate
----------------------------------------------------------

SELECT

    city,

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

GROUP BY city

ORDER BY failure_rate DESC;


----------------------------------------------------------
-- 5. Highest Failed Payment Value
----------------------------------------------------------

SELECT

    merchant_category,

    ROUND(
        SUM(amount),
        2
    ) AS failed_payment_value

FROM transactions

WHERE payment_status='Failed'

GROUP BY merchant_category

ORDER BY failed_payment_value DESC;


----------------------------------------------------------
-- 6. Slow Payments
----------------------------------------------------------

SELECT

    payment_status,

    ROUND(
        AVG(payment_duration_sec),
        2
    ) AS average_duration

FROM transactions

GROUP BY payment_status;