import pytest
from pandera.errors import SchemaError

from churn_service.data import make_month
from churn_service.schema import RAW_SCHEMA


def test_good_data_passes():
    RAW_SCHEMA.validate(make_month("2026-01", 200))


@pytest.mark.parametrize(
    "broken", [{"plan": "gold"}, {"monthly_fee": -5.0}, {"churned": 7}, {"customer_id": "same one"}]
)
def test_broken_data_is_stopped(broken):
    with pytest.raises(SchemaError):
        RAW_SCHEMA.validate(make_month("2026-01", 200).assign(**broken))
