import streamlit as st
from src.model import load_phase_plan, DEFAULT_RATES, scenario_summary

st.set_page_config(page_title='Legal Project Budget Playbook', layout='wide')
st.title('Legal Project Budget Playbook')
st.caption('Prototype for reducing outside counsel spend through matter planning and staffing design.')

plan = load_phase_plan()

st.sidebar.header('Rates')
partner = st.sidebar.number_input('Partner rate', value=DEFAULT_RATES['partner'])
associate = st.sidebar.number_input('Associate rate', value=DEFAULT_RATES['associate'])
staff_attorney = st.sidebar.number_input('Staff attorney rate', value=DEFAULT_RATES['staff_attorney'])
vendor = st.sidebar.number_input('Vendor rate', value=DEFAULT_RATES['vendor'])
fee_discount = st.sidebar.slider('Blended/AFA discount', 0.0, 0.30, 0.10, 0.01)
cap_amount = st.sidebar.number_input('Capped fee', value=285000)

st.subheader('Sample Matter Phase Plan')
st.dataframe(plan, use_container_width=True)

summary = scenario_summary(
    plan,
    rates={'partner':partner,'associate':associate,'staff_attorney':staff_attorney,'vendor':vendor},
    fee_discount=fee_discount,
    cap_amount=cap_amount
)

c1, c2, c3, c4 = st.columns(4)
c1.metric('Hourly Baseline', f"${summary['hourly_total']:,.0f}")
c2.metric('Blended / Discounted', f"${summary['blended_total']:,.0f}")
c3.metric('Capped Fee Scenario', f"${summary['capped_total']:,.0f}")
c4.metric('Estimated Savings', f"${summary['estimated_savings']:,.0f}")

st.subheader('Interpretation')
st.write(
    'Use this model to compare staffing mixes and fee arrangements before approving a matter budget. '
    'The goal is to shift work to the right-cost resource and improve predictability before spend escalates.'
)
