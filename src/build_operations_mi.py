from pathlib import Path

import pandas as pd


RAW_PATH = Path("data/raw/payment_events.csv")
PROCESSED_DIR = Path("data/processed")
CHART_DIR = Path("dashboard/screenshots")


def add_sla_flags(df):
    """Return payment events with outcome-aware SLA pass and breach flags."""
    assessed = df.copy()
    completed_within_target = assessed["payment_status"].eq("Completed") & assessed[
        "processing_seconds"
    ].le(assessed["sla_target_seconds"])
    assessed["sla_breach_flag"] = (~completed_within_target).astype(int)
    assessed["sla_pass_flag"] = 1 - assessed["sla_breach_flag"]
    return assessed


def svg_bar_chart(df, label_col, value_col, title, output_path, value_format="{:.1%}"):
    width = 940
    height = 500
    margin_left = 245
    margin_right = 85
    margin_top = 72
    bar_gap = 18
    bar_height = 42
    plot_width = width - margin_left - margin_right
    max_value = max(df[value_col].max(), 0.01)

    rows = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="32" y="42" font-family="Arial" font-size="24" font-weight="700" fill="#172033">{title}</text>',
    ]
    for idx, row in df.reset_index(drop=True).iterrows():
        y = margin_top + idx * (bar_height + bar_gap)
        bar_width = int((row[value_col] / max_value) * plot_width)
        rows.extend(
            [
                f'<text x="32" y="{y + 28}" font-family="Arial" font-size="15" fill="#172033">{row[label_col]}</text>',
                f'<rect x="{margin_left}" y="{y}" width="{bar_width}" height="{bar_height}" rx="4" fill="#6d28d9"/>',
                f'<text x="{margin_left + bar_width + 12}" y="{y + 28}" font-family="Arial" font-size="15" fill="#172033">{value_format.format(row[value_col])}</text>',
            ]
        )
    rows.append("</svg>")
    output_path.write_text("\n".join(rows), encoding="utf-8")


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(RAW_PATH, parse_dates=["initiated_datetime"])
    df["payment_date"] = df["initiated_datetime"].dt.date.astype(str)
    df["initiated_hour"] = df["initiated_datetime"].dt.hour
    df = add_sla_flags(df)
    df["exception_category"] = df["exception_reason"].replace({"None": "No exception"})

    channel_summary = (
        df.groupby("payment_channel", as_index=False)
        .agg(
            payments=("payment_id", "count"),
            sla_pass_rate=("sla_pass_flag", "mean"),
            exception_rate=("exception_flag", "mean"),
            failed_payment_rate=("failed_flag", "mean"),
            rework_rate=("rework_flag", "mean"),
            avg_processing_seconds=("processing_seconds", "mean"),
            total_value=("amount", "sum"),
        )
        .sort_values("sla_pass_rate")
    )
    exception_summary = (
        df[df["exception_flag"] == 1]
        .groupby("exception_reason", as_index=False)
        .agg(
            exceptions=("payment_id", "count"),
            sla_breach_rate=("sla_breach_flag", "mean"),
            failed_payment_rate=("failed_flag", "mean"),
            avg_processing_seconds=("processing_seconds", "mean"),
            total_value=("amount", "sum"),
        )
        .sort_values(["exceptions", "sla_breach_rate"], ascending=[False, False])
    )
    daily_summary = (
        df.groupby("payment_date", as_index=False)
        .agg(
            payments=("payment_id", "count"),
            sla_pass_rate=("sla_pass_flag", "mean"),
            exception_rate=("exception_flag", "mean"),
            failed_payment_rate=("failed_flag", "mean"),
            avg_processing_seconds=("processing_seconds", "mean"),
        )
        .sort_values("payment_date")
    )
    hourly_summary = (
        df.groupby("initiated_hour", as_index=False)
        .agg(
            payments=("payment_id", "count"),
            sla_pass_rate=("sla_pass_flag", "mean"),
            exception_rate=("exception_flag", "mean"),
            avg_processing_seconds=("processing_seconds", "mean"),
        )
        .sort_values("initiated_hour")
    )
    root_cause_actions = exception_summary.copy()
    action_map = {
        "Technical retry": "Review platform retry logic and batch failure alerts",
        "Beneficiary name mismatch": "Improve confirmation-of-payee messaging and customer prompts",
        "Insufficient funds": "Improve pre-submission balance validation",
        "Sanctions screening": "Tune screening thresholds and queue prioritisation",
        "Sort code validation": "Strengthen sort-code validation before submission",
        "Fraud review": "Separate fraud-review SLA and investigator capacity MI",
    }
    root_cause_actions["recommended_action"] = root_cause_actions["exception_reason"].map(action_map)

    df.to_csv(PROCESSED_DIR / "payment_events_assessed.csv", index=False)
    channel_summary.to_csv(PROCESSED_DIR / "channel_sla_summary.csv", index=False)
    exception_summary.to_csv(PROCESSED_DIR / "exception_root_cause_summary.csv", index=False)
    daily_summary.to_csv(PROCESSED_DIR / "daily_sla_summary.csv", index=False)
    hourly_summary.to_csv(PROCESSED_DIR / "hourly_operations_summary.csv", index=False)
    root_cause_actions.to_csv(PROCESSED_DIR / "root_cause_action_plan.csv", index=False)

    svg_bar_chart(
        channel_summary,
        "payment_channel",
        "sla_pass_rate",
        "SLA Pass Rate by Payment Channel",
        CHART_DIR / "sla_pass_rate_by_channel.svg",
    )
    svg_bar_chart(
        exception_summary,
        "exception_reason",
        "sla_breach_rate",
        "SLA Breach Rate by Exception Reason",
        CHART_DIR / "sla_breach_rate_by_exception.svg",
    )

    print("Created assessed payments, operations MI summaries, action plan, and SVG charts.")


if __name__ == "__main__":
    main()
