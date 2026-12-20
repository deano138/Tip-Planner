import streamlit as st

st.title("Tip Income Planner")

st.write("Hello! Let's track some money.")

st.header("Log a shift")

shift_date = st.date_input("Date")

hours = st.number_input("Hours worked", min_value=0, max_value=24, step =1, )

minutes = st.number_input("Minutes", min_value=0, max_value=59, step=1)

cash_tips = st.number_input("Cash tips ($)", min_value=0.0, step=1.0)

card_tips = st.number_input("Card tips ($)", min_value=0.0, step=1.0)

total_sales = st.number_input("Total sales ($)", min_value=0.0, step=1.0)

shift_hours = hours+minutes/60

st.write(f"shift length: {shift_hours:.2f} hours")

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
