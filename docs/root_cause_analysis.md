# Root-Cause Analysis

## Operational Themes

- Technical retry exceptions create processing delays and should be monitored separately from customer-caused failures.
- Beneficiary name mismatch can be reduced through clearer confirmation-of-payee prompts.
- Insufficient funds failures should be reduced through pre-submission validation.
- Sanctions and fraud review queues require separate SLA ownership because they depend on investigation capacity.

## Recommended Actions

- Introduce a daily root-cause MI pack for payments operations.
- Track SLA pass rate by channel and exception reason.
- Separate preventable failures from control-driven review exceptions.
- Use hourly trend analysis to identify capacity pressure windows.
- Assign action owners to the top three exception categories each month.
