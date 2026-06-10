-- SLA pass rate by payment channel

SELECT
  payment_channel,
  COUNT(*) AS payments,
  AVG(CASE WHEN processing_seconds <= sla_target_seconds THEN 1 ELSE 0 END) AS sla_pass_rate,
  AVG(processing_seconds) AS avg_processing_seconds
FROM payment_events
GROUP BY payment_channel
ORDER BY sla_pass_rate ASC;

-- Exception root cause summary
SELECT
  exception_reason,
  COUNT(*) AS exception_count,
  AVG(processing_seconds) AS avg_processing_seconds
FROM payment_events
WHERE exception_flag = 1
GROUP BY exception_reason
ORDER BY exception_count DESC;

