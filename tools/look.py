"""SQL query straight into parquet-files, without servers and loads into database"""

import duckdb

print(
    duckdb.sql("""
        select month, count(*) as customers, round(avg(churned), 3) as churn_rate
        from 'data/raw/*.parquet'
        group by month
        order by month    
    """)
)
