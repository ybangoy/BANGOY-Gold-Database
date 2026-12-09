# Gold Tier Duckdb Streamlit Dashboard

run this on powershell: streamlit run app.py

Instruction: take home activity, in the last activity, make a dashboard using streamlit dont use pandas, use raw query using duckdb. Deadline dec 9

---

So, this is a continuation from last activity bronze and silver tier parquet database.

First, it was built on the Bronze tier (extract.py to bronze.parquet), 

Second, the Silver tier (transform.py to silver.parquet) layer.

Lastly, for the gold layer it was then build upon another python file app.py serves as the Gold tier dashboard built with Streamlit and DuckDB. 

Instead of using Pandas, it runs raw DuckDB SQL queries directly against silver.parquet to display the total session count, cleaned Silver records, and bar chart breakdowns by browser, operating system, device type, and purchase status.
