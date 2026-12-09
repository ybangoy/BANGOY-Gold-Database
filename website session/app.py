import duckdb
import streamlit as st

st.title("Website Session Analytics")

silver_sessions = duckdb.sql("""
    SELECT *
    FROM 'silver.parquet'
""")

session_count = duckdb.sql("""
    SELECT COUNT(*) AS session_count
    FROM 'silver.parquet'
""")

browser_counts = duckdb.sql("""
    SELECT browser,
        COUNT(*) AS session_count
    FROM 'silver.parquet'
    GROUP BY browser
""")

os_counts = duckdb.sql("""
    SELECT os,
        COUNT(*) AS session_count
    FROM 'silver.parquet'
    GROUP BY os
""")

device_counts = duckdb.sql("""
    SELECT device_type,
        COUNT(*) AS session_count
    FROM 'silver.parquet'
    GROUP BY device_type
""")

purchase_counts = duckdb.sql("""
    SELECT session_purchase_made,
        COUNT(*) AS session_count
    FROM 'silver.parquet'
    GROUP BY session_purchase_made
""")

st.subheader("Session Count")
st.dataframe(session_count)

st.subheader("Cleaned Silver Records")
st.dataframe(silver_sessions)

st.subheader("Browser Breakdown")
st.bar_chart(browser_counts, x="browser", y="session_count")

st.subheader("Operating System Breakdown")
st.bar_chart(os_counts, x="os", y="session_count")

st.subheader("Device Type Breakdown")
st.bar_chart(device_counts, x="device_type", y="session_count")

st.subheader("Purchase Breakdown")
st.bar_chart(purchase_counts, x="session_purchase_made", y="session_count")
