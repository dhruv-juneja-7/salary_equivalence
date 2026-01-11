import streamlit as st

EXCHANGE_RATES = {
    "US": 1.0,
    "India": 83.0
}

PPP = {
    "US": 1.0,
    "India": 23.5
}

def currency_conversion(salary, from_country, to_country):
    return salary * (EXCHANGE_RATES[to_country]/EXCHANGE_RATES[from_country])

def ppp_conversion(salary, from_country, to_country):
    return salary * (PPP[to_country]/PPP[from_country])

# Streamline UI

st.set_page_config(page_title="Salary Equivalance", layout="centered")
st.title("Salary Comparison: Exchange Rate vs PPP")
st.caption("Compare nominal currency conversion with purchasing power parity PPP")

salary = st.number_input(
    "Annual Salary",
    min_value=0,
    value=30000,
    step=1000,
    help="Enter annual salary in source country"
)

from_country = st.selectbox("From Country", ["India"])
to_country = st.selectbox("To Country", ["US"])

fx_salary = currency_conversion(salary, from_country, to_country)
ppp_salary = ppp_conversion(salary, from_country, to_country)

st.divider()

st.subheader("Results")

col1, col2 = st.columns(2)

# ₹

with col1:
    st.metric("Exchange Rate Conversion",
              f"$ {fx_salary:,.0f}", 
              help="Converted using market exchange rate"
              )

with col2:
    st.metric("PPP Conversion",
              f"$ {ppp_salary:,.0f}",
              help="Converted using world bank PPP")

st.divider()

st.caption(
    "Exchange rates show how much money you get. "
    "PPP shows how much life that money can buy."
)


# City-level relative cost indices (approx, Numbeo-inspired)
# Base city: US = 1.0

CITY_COST_INDEX = {
    "US" : {
        "rent": 1.0,
        "food": 1.0,
        "transport": 1.0
    },
    "India": {
        "rent": 0.25,
        "food": 0.30,
        "transport": 0.35
    }
}

WEIGHTS = {
    "rent": 0.40,
    "food": 0.30,
    "transport": 0.15
}

def city_adjusted_app(salary, from_country, to_country):
    base_ppp_salary = ppp_conversion(salary, from_country, to_country)

    adjustment_factor = 0
    for category, weight in WEIGHTS.items():
        ratio = (CITY_COST_INDEX[to_country][category]/
                 CITY_COST_INDEX[from_country][category])
        
        adjustment_factor += ratio * weight

    return base_ppp_salary * adjustment_factor

city_salary = city_adjusted_app(salary, from_country, to_country)

st.divider()

st.subheader("Lifestyle-Adjusted Estimate")

st.metric(
    "City-Level Adjusted Salary", 
    f"$ {city_salary:,.0f}",
    help="PPP adjusted further rent food and transport costs"
)