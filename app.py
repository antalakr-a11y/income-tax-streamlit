import streamlit as st
from tax_calculator import calculate_tax

st.title("Income Tax Calculator (AY 2025-26)")
st.write("Calculate your income tax instantly using the latest slabs.")

income = st.number_input("Enter your annual income (₹):", min_value=0.0, step=1000.0)

if st.button("Calculate Tax"):
    basic_tax, cess_amount, total_payable = calculate_tax(income)

    st.subheader("Tax Calculation Result")
    st.write(f"**Taxable Income:** ₹{income:,.2f}")
    st.write(f"**Basic Tax:** ₹{basic_tax:,.2f}")
    st.write(f"**Health & Education Cess (4%):** ₹{cess_amount:,.2f}")
    st.write(f"### Total Tax Payable: ₹{total_payable:,.2f}")
