import streamlit as st
import pandas as pd

st.set_page_config(page_title="Punggol Smart Commute & Energy", page_icon="🌱", layout="centered")

st.title("🌱 Punggol Green Commute & Home Energy Optimizer")
st.caption("Aligned with Singapore Green Plan 2030 | Youth Civic Tech Prototype")
st.write("Analyze daily school commute carbon savings around Punggol and benchmark household electricity use against Singapore national averages.")

tab1, tab2, tab3 = st.tabs(
    ("🚆 Punggol Commute Carbon Tracker", "⚡ Singapore HDB Energy Benchmark", "📑 Policy & Campus Insights")
)

with tab1:
    st.subheader("Daily Commute to GIIS SMART Campus (Punggol)")
    distance_km = st.slider("One-way distance to campus (km)", min_value=1.0, max_value=25.0, value=5.0, step=0.5)
    mode = st.selectbox(
        "Primary Transport Mode",
        ("MRT / Punggol LRT + Walk", "Public Bus", "Hybrid / EV Car", "Petrol Car / Grab"),
    )

    emission_factors = {
        "MRT / Punggol LRT + Walk": 0.013,
        "Public Bus": 0.045,
        "Hybrid / EV Car": 0.095,
        "Petrol Car / Grab": 0.192,
    }

    school_days = 200
    annual_km = distance_km * 2 * school_days
    yearly_co2 = round(annual_km * emission_factors.get(mode, 0.013), 1)
    petrol_co2 = round(annual_km * emission_factors.get("Petrol Car / Grab", 0.192), 1)
    saved_co2 = round(petrol_co2 - yearly_co2, 1)
    trees_equivalent = round(saved_co2 / 21.0, 1)

    col1, col2, col3 = st.columns(3)
    col1.metric("Annual Commute CO₂", f"{yearly_co2} kg")
    col2.metric("CO₂ Saved vs. Car", f"{saved_co2} kg")
    col3.metric("Tree Equivalent", f"{trees_equivalent} trees/yr")

    comp_df = pd.DataFrame(
        {
            "Transport Mode": tuple(emission_factors.keys()),
            "Annual CO₂ (kg)": tuple(round(annual_km * factor, 1) for factor in emission_factors.values()),
        }
    )
    st.bar_chart(comp_df.set_index("Transport Mode"))

    if mode == "Petrol Car / Grab":
        st.warning("Switching to Punggol LRT/MRT + Walk cuts your annual school commute emissions by over 90%.")
    else:
        st.success(f"Your commute saves ~{saved_co2} kg of CO₂ per school year compared to a private petrol car.")

with tab2:
    st.subheader("Singapore Household Electricity Comparison (kWh/month)")

    national_avgs = {
        "1- & 2-Room HDB": 175,
        "3-Room HDB": 270,
        "4-Room HDB": 370,
        "5-Room / Exec HDB": 460,
        "Condominium": 560,
    }

    energy_df = pd.DataFrame(
        {
            "Dwelling Type": tuple(national_avgs.keys()),
            "National Avg (kWh)": tuple(national_avgs.values()),
        }
    )

    col_a, col_b = st.columns(2)
    with col_a:
        flat_type = st.selectbox("Select Dwelling Type", tuple(national_avgs.keys()), index=2)
    with col_b:
        user_kwh = st.number_input("Your Monthly Usage (kWh from SP App/Bill)", min_value=50, max_value=2500, value=350)

    avg_val = national_avgs.get(flat_type, 370)
    diff = user_kwh - avg_val
    est_co2_month = round(user_kwh * 0.408, 1)

    m1, m2, m3 = st.columns(3)
    m1.metric("Your Usage", f"{user_kwh} kWh")
    m2.metric(f"{flat_type} Avg", f"{avg_val} kWh")
    m3.metric("Monthly Carbon Footprint", f"{est_co2_month} kg CO₂")

    st.bar_chart(energy_df.set_index("Dwelling Type"))

    if diff <= 0:
        st.success(f"Great efficiency! Your household uses {abs(diff)} kWh LESS per month than the Singapore {flat_type} average.")
    else:
        potential_save_kwh = round(user_kwh * 0.06)
        potential_save_sgd = round(potential_save_kwh * 0.32 * 12, 2)
        st.info(
            f"Your household uses {diff} kWh MORE than the Singapore {flat_type} average. "
            f"Tip: Raising air-con temperature from 23°C to 25°C saves ~{potential_save_kwh} kWh/month (~S${potential_save_sgd}/year)."
        )

with tab3:
    st.subheader("Key Takeaways for Punggol Schools & Town Councils")
    st.markdown(
        """
        1. **First/Last-Mile Micro-Mobility & LRT Integration:** A 5 km daily car trip to Punggol campuses emits ~384 kg CO₂/year per student—switching 100 students to Punggol LRT/Bus saves over **35 tonnes of CO₂ annually**.
        2. **Peak-Hour Staggering:** Shifting morning arrival windows by 15 minutes eases Punggol LRT feeder congestion while keeping commuters on low-carbon public transit.
        3. **Student-Led Home Energy Audits:** Pairing SP Group digital meter tracking with student benchmarking directly supports the **Singapore Green Plan 2030** Sustainable Living targets.
        """
    )
