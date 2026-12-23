import pandera.pandas as pa

RAW_SCHEMA = pa.DataFrameSchema(
    {
        "customer_id": pa.Column(str, unique=True),
        "tenure_months": pa.Column(int, pa.Check.in_range(0, 600)),
        "monthly_fee": pa.Column(float, pa.Check.gt(0)),
        "support_calls": pa.Column(int, pa.Check.ge(0)),
        "usage_gb": pa.Column(float, pa.Check.ge(0)),
        "plan": pa.Column(str, pa.Check.isin(["basic", "standard", "premium"])),
        "payment_method": pa.Column(str, pa.Check.isin(["card", "invoice", "wallet"])),
        "churned": pa.Column(int, pa.Check.isin([0, 1])),
    },
    coerce=True,
)
