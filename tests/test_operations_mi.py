import pandas as pd

from src.build_operations_mi import add_sla_flags


def test_sla_pass_requires_successful_completion_within_target():
    events = pd.DataFrame(
        {
            "payment_status": ["Completed", "Completed", "Failed", "Reworked"],
            "processing_seconds": [90, 121, 90, 90],
            "sla_target_seconds": [120, 120, 120, 120],
        }
    )

    assessed = add_sla_flags(events)

    assert assessed["sla_pass_flag"].tolist() == [1, 0, 0, 0]
    assert assessed["sla_breach_flag"].tolist() == [0, 1, 1, 1]


def test_add_sla_flags_does_not_mutate_source_data():
    events = pd.DataFrame(
        {
            "payment_status": ["Completed"],
            "processing_seconds": [90],
            "sla_target_seconds": [120],
        }
    )

    add_sla_flags(events)

    assert "sla_pass_flag" not in events.columns
    assert "sla_breach_flag" not in events.columns
