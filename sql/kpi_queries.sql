-- =====================================================
-- PAYMENTPULSE
-- Core Product KPIs
-- =====================================================

----------------------------------------------------------
-- 1. Total Transactions
----------------------------------------------------------

SELECT COUNT(*) AS total_transactions
FROM transactions;


----------------------------------------------------------
-- 2. Successful Transactions
----------------------------------------------------------

SELECT COUNT(*) AS successful_transactions
FROM transactions
WHERE payment_status = 'Success';


----------------------------------------------------------
-- 3. Failed Transactions
----------------------------------------------------------

SELECT COUNT(*) AS failed_transactions
FROM transactions
WHERE payment_status = 'Failed';


----------------------------------------------------------
-- 4. Payment Success Rate
----------------------------------------------------------

SELECT
ROUND(
100.0 *
SUM(CASE WHEN payment_status='Success' THEN 1 ELSE 0 END)
/ COUNT(*),
2
) AS payment_success_rate
FROM transactions;


----------------------------------------------------------
-- 5. Payment Failure Rate
----------------------------------------------------------

SELECT
ROUND(
100.0 *
SUM(CASE WHEN payment_status='Failed' THEN 1 ELSE 0 END)
/ COUNT(*),
2
) AS payment_failure_rate
FROM transactions;


----------------------------------------------------------
-- 6. Average Transaction Amount
----------------------------------------------------------

SELECT
ROUND(AVG(amount),2) AS average_transaction_amount
FROM transactions;


----------------------------------------------------------
-- 7. Total Payment Volume
----------------------------------------------------------

SELECT
ROUND(SUM(amount),2) AS total_payment_volume
FROM transactions;


----------------------------------------------------------
-- 8. Average Payment Duration
----------------------------------------------------------

SELECT
ROUND(AVG(payment_duration_sec),2)
AS average_payment_duration_seconds
FROM transactions;


----------------------------------------------------------
-- 9. Success vs Failure Count
----------------------------------------------------------

SELECT
payment_status,
COUNT(*) AS transactions
FROM transactions
GROUP BY payment_status;


----------------------------------------------------------
-- 10. Retry Rate
----------------------------------------------------------

SELECT
ROUND(
100.0 *
SUM(CASE WHEN retry_count>0 THEN 1 ELSE 0 END)
/ COUNT(*),
2
) AS retry_rate
FROM transactions;