from churn_service.data import make_month


def test_same_month_gives_same_data():
    """Reproducibility: same input gives same data"""
    assert make_month("2026-01", 200).equals(make_month("2026-01", 200))


def test_drift_really_changes_the_world():
    calm, changed = make_month("2026-01"), make_month("2026-01", drift=1.0)
    assert changed["support_calls"].mean() > calm["support_calls"].mean() + 1
