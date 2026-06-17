# Faster Payments Operations MI

UK payments operations MI case study covering Faster Payments SLA monitoring, exception analysis, failed payment rates, SQL KPI logic, root-cause actions, and dashboard-ready reporting outputs.

## Business Problem

Payments operations teams need reliable management information to monitor processing performance, reduce exceptions, and protect customer experience. This project models operational reporting for Faster Payments using synthetic payment event data, SLA pass rates, exception root causes, failed payment rates, and recommended improvement actions.

## Executive Summary

- Built a synthetic Faster Payments event dataset with 12,000 payment records.
- Calculated SLA pass/fail outcomes using processing time and operational SLA targets.
- Produced channel, daily, hourly, and exception root-cause MI.
- Created a root-cause action plan for operations stakeholders.
- Added SQL reporting queries, dashboard preview charts, data dictionary, and KPI definitions.

## Key Results

| Payment Channel | Payments | SLA Pass Rate | Exception Rate | Failed Payment Rate | Avg Processing Seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| Mobile | 5,104 | 96.5% | 3.6% | 0.3% | 47.2 |
| Online | 3,578 | 96.0% | 3.4% | 0.4% | 59.1 |
| API | 2,004 | 92.8% | 5.7% | 0.7% | 74.5 |
| Branch | 719 | 87.5% | 6.3% | 1.1% | 96.3 |
| Telephone | 595 | 84.0% | 4.4% | 0.5% | 104.4 |

The MI highlights that assisted channels have lower SLA performance and higher average processing time, while exception types such as beneficiary name mismatch, sanctions screening, technical retry, and fraud review drive the highest SLA breach rates.

## Dashboard Preview

![SLA pass rate by payment channel](dashboard/screenshots/sla_pass_rate_by_channel.svg)

![SLA breach rate by exception reason](dashboard/screenshots/sla_breach_rate_by_exception.svg)

## Repository Structure

```text
data/
  raw/payment_events.csv
  processed/payment_events_assessed.csv
  processed/channel_sla_summary.csv
  processed/exception_root_cause_summary.csv
  processed/daily_sla_summary.csv
  processed/hourly_operations_summary.csv
  processed/root_cause_action_plan.csv
dashboard/
  screenshots/sla_pass_rate_by_channel.svg
  screenshots/sla_breach_rate_by_exception.svg
docs/
  kpi_definitions.md
  root_cause_analysis.md
sql/
  operations_mi_queries.sql
src/
  generate_sample_data.py
  build_operations_mi.py
```

## Tools Used

- Python: pandas and numpy for synthetic event data, SLA logic, and MI outputs
- SQL: channel SLA, exception root cause, daily trend, hourly operational pressure
- Dashboarding: Power BI/Tableau-ready summaries and SVG preview charts
- Business analysis: KPI definitions, root-cause actions, operations improvement recommendations

## Key Business Questions

- What share of payments meet SLA by channel?
- Which exception types create the largest operational delay?
- Which channels or time windows show operational pressure?
- Which actions reduce repeat failures and rework?

## Business Recommendations

- Prioritise assisted-channel process improvements for branch and telephone journeys.
- Improve confirmation-of-payee messaging to reduce beneficiary name mismatch exceptions.
- Review technical retry logic and alerting because retry exceptions create high processing delays.
- Separate sanctions and fraud review SLA ownership because those queues depend on control team capacity.
- Track SLA pass rate, exception rate, failed payment rate, rework rate, and average processing time daily.

## How To Reproduce

```powershell
python src/generate_sample_data.py
python src/build_operations_mi.py
```

If Python is not on PATH, run the scripts from any Python environment with `pandas` and `numpy` installed.

## Data Privacy

All data in this project is synthetic and created for portfolio demonstration only. It does not contain real customer, bank, or personally identifiable data.

## Suggested GitHub Topics

`uk-banking`, `payments`, `operations-mi`, `sql`, `power-bi`, `business-analysis`, `data-analysis`, `financial-services`
