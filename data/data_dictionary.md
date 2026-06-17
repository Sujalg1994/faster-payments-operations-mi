# Data Dictionary

| Field | Description |
| --- | --- |
| payment_id | Synthetic Faster Payments event identifier |
| initiated_datetime | Payment initiation timestamp |
| payment_channel | Mobile, online, branch, API, or telephone |
| payment_type | Type of payment instruction |
| amount | Payment value in GBP |
| sla_target_seconds | Operational SLA target |
| processing_seconds | Actual processing time |
| exception_flag | Whether the payment hit an exception |
| exception_reason | Root-cause category for exceptions |
| payment_status | Completed, failed, or reworked |
| rework_flag | Whether payment required rework |
| failed_flag | Whether payment failed |
| sla_breach_flag | Whether processing exceeded SLA target |
| sla_pass_flag | Whether payment met SLA |
| payment_date | Reporting date |
| initiated_hour | Hour of initiation |
