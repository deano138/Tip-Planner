import streamlit as st

import sqlite3

import pandas as pd



conn = sqlite3.connect("tips.db")

conn.execute("""
    CREATE TABLE IF NOT EXISTS shifts(
        id INTEGER PRIMARY KEY,
        shift_date TEXT NOT NULL,
        shift_type TEXT NOT NULL,
        job_code TEXT NOT NULL,
        shift_hours REAL NOT NULL,
        cash_tips REAL NOT NULL,
        card_tips REAL NOT NULL,
        total_sales REAL NOT NULL,
        UNIQUE(shift_date, shift_type, job_code)
    )
""")

conn.commit()

st.title("Tip Income Planner")

st.write("Hello! Let's track some money.")

st.header("Log a shift")

shift_date = st.date_input("Date")

hours = st.number_input("Hours worked", min_value=0, max_value=24, step=1)

minutes = st.number_input("Minutes", min_value=0, max_value=59, step=1)

cash_tips = st.number_input("Cash tips ($)", min_value=0.0, step=1.0)

card_tips = st.number_input("Card tips ($)", min_value=0.0, step=1.0)

total_sales = st.number_input("Total sales ($)", min_value=0.0, step=1.0)

shift_hours = hours+minutes/60

st.write(f"Shift length: {shift_hours:.2f} hours")

total_tips = cash_tips + card_tips

st.write(f"Total tips: ${total_tips:.2f}")

if shift_hours > 0:

    hourly_rate = total_tips / shift_hours

    st.write(f"Tip rate: ${hourly_rate:.2f}/hr")

else:

    st.write("Enter your hours to see your hourly rate.")

if total_sales > 0:

    tip_pct = total_tips / total_sales

    st.write(f"Tip percentage: {tip_pct:.1%}")

if st.button("Save shift"):

    conn.execute(

        "INSERT INTO shifts (shift_date, shift_hours, cash_tips, card_tips, total_sales) VALUES(?,?,?,?,?)",

        (str(shift_date), shift_hours, cash_tips, card_tips, total_sales),

    )

    conn.commit()

    st.success("Shift saved!")

st.header("Saved shifts")

saved = pd.read_sql_query("SELECT * FROM shifts ORDER BY shift_date DESC", conn)

st.dataframe(saved)

st.header("weekly totals")

weekly = pd.read_sql_query("""
    SELECT strftime('%Y-%W', shift_date) AS week,
        COUNT(*) AS shifts,
        ROUND(SUM(cash_tips + card_tips), 2) AS total_tips,
        ROUND(SUM(shift_hours), 2) AS total_hours,
        ROUND(SUM(cash_tips + card_tips) / SUM(shift_hours), 2) AS tip_rate
    FROM shifts
    GROUP BY week
    ORDER BY week DESC
""", conn)

st.dataframe(weekly)

st.header("Monthly totals")

monthly = pd.read_sql_query("""
    SELECT strftime('%Y-%m', shift_date) AS month,
        COUNT(*) AS shifts,
        ROUND(SUM(cash_tips + card_tips), 2) AS total_tips,
        ROUND(SUM(shift_hours), 2) AS total_hours,
        ROUND(SUM(cash_tips + card_tips) / SUM(shift_hours), 2) AS tip_rate
    FROM shifts
    GROUP BY month
    ORDER BY month DESC
""", conn)

st.dataframe(monthly)

