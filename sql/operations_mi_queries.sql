-- SLA pass rate by payment channel

SELECT
  payment_channel,
  COUNT(*) AS payments,
  AVG(
    CASE
      WHEN payment_status = 'Completed'
        AND processing_seconds <= sla_target_seconds
      THEN 1 ELSE 0
    END
  ) AS sla_pass_rate,
  AVG(exception_flag) AS exception_rate,
  AVG(failed_flag) AS failed_payment_rate,
  AVG(rework_flag) AS rework_rate,
  AVG(processing_seconds) AS avg_processing_seconds,
  SUM(amount) AS total_value
FROM payment_events
GROUP BY payment_channel
ORDER BY sla_pass_rate ASC;

-- Exception root cause summary
SELECT
  exception_reason,
  COUNT(*) AS exception_count,
  AVG(
    CASE
      WHEN payment_status = 'Completed'
        AND processing_seconds <= sla_target_seconds
      THEN 0 ELSE 1
    END
  ) AS sla_breach_rate,
  AVG(failed_flag) AS failed_payment_rate,
  AVG(processing_seconds) AS avg_processing_seconds,
  SUM(amount) AS total_value
FROM payment_events
WHERE exception_flag = 1
GROUP BY exception_reason
ORDER BY exception_count DESC;

-- Daily SLA trend
SELECT
  payment_date,
  COUNT(*) AS payments,
  AVG(sla_pass_flag) AS sla_pass_rate,
  AVG(exception_flag) AS exception_rate,
  AVG(failed_flag) AS failed_payment_rate,
  AVG(processing_seconds) AS avg_processing_seconds
FROM payment_events
GROUP BY payment_date
ORDER BY payment_date;

-- Hourly operational pressure
SELECT
  initiated_hour,
  COUNT(*) AS payments,
  AVG(sla_pass_flag) AS sla_pass_rate,
  AVG(exception_flag) AS exception_rate,
  AVG(processing_seconds) AS avg_processing_seconds
FROM payment_events
GROUP BY initiated_hour
ORDER BY initiated_hour;
