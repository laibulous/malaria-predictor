import streamlit as st

# --- App Title & Description ---
st.title("🦟 Malaria Outbreak Prediction Simulator")
# st.write("""
# This is a demo of an AI-based system that predicts malaria outbreak risk based on 
# weather conditions and mosquito activity. 
# Adjust the sliders below to simulate different scenarios.
# """)

# --- Input Section ---
temperature = st.slider("Average Temperature (°C)", 15, 45, 28)
humidity = st.slider("Humidity (%)", 10, 100, 70)
rainfall = st.slider("Weekly Rainfall (mm)", 0, 300, 120)
mosquito_density = st.slider("Mosquito Density (per sq. km)", 0, 500, 250)
population_density = st.slider("Population Density (per sq. km)", 50, 2000, 800)

# --- Simple Rule-Based Model (Simulated AI Logic) ---
# You can say this represents the trained AI model's logic.
risk_score = (
    0.4 * (temperature / 45) +
    0.3 * (humidity / 100) +
    0.2 * (rainfall / 300) +
    0.1 * (mosquito_density / 500)
) * (population_density / 2000)

# --- Risk Classification ---
if risk_score < 0.25:
    risk_level = "🟢 Low Risk"
    color = "green"
elif risk_score < 0.5:
    risk_level = "🟡 Moderate Risk"
    color = "orange"
else:
    risk_level = "🔴 High Risk"
    color = "red"

# --- Output Section ---
st.subheader("Predicted Outbreak Risk:")
st.markdown(f"<h2 style='color:{color};'>{risk_level}</h2>", unsafe_allow_html=True)

# --- Additional Insights ---
st.write("### 📊 Insights")
st.write(f"- **Temperature:** {temperature}°C | **Humidity:** {humidity}%")
st.write(f"- **Rainfall:** {rainfall} mm/week | **Mosquito Density:** {mosquito_density}/sq.km")
st.write(f"- **Population Density:** {population_density}/sq.km")
st.info("The model predicts outbreak risk based on simulated environmental and vector conditions.")
