import streamlit as st
import requests

import os

# Constants
# Use environment variable for backend URL to easily switch between local and docker networks
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/api/v1/evaluate-scheme")

st.set_page_config(
    page_title="Dharma in the Code - Governance Dashboard",
    page_icon="⚖️",
    layout="centered"
)

st.title("⚖️ Dharma in the Code")
st.subheader("Public Sector Governance & Social Welfare Eligibility")

st.markdown("""
This dashboard allows administrative officers to evaluate a citizen's eligibility for social welfare programs using unbiased AI models.
""")

st.divider()

# Form for user input
with st.form("citizen_evaluation_form"):
    st.write("### Enter Citizen Details")

    col1, col2 = st.columns(2)

    with col1:
        citizen_id = st.text_input("Citizen ID", value="C0001", help="Unique identifier for the citizen")
        age = st.number_input("Age", min_value=18, max_value=120, value=30)
        annual_income = st.number_input("Annual Income (INR)", min_value=0, value=150000, step=10000)

    with col2:
        occupation_mapping = {
            "Farmer": 1,
            "Unemployed": 2,
            "Salaried": 3,
            "Business": 4
        }
        occupation = st.selectbox("Occupation", options=list(occupation_mapping.keys()))
        region = st.selectbox("Region", options=["North", "South", "East", "West", "Central", "North-East"])
        dependents = st.number_input("Number of Dependents", min_value=0, max_value=20, value=2)

    submit_button = st.form_submit_button(label="Evaluate Eligibility")

# Handle form submission
if submit_button:
    # Prepare payload
    payload = {
        "Citizen_ID": citizen_id,
        "Age": age,
        "Annual_Income_INR": annual_income,
        "Occupation_Code": occupation_mapping[occupation],
        "Region": region,
        "Number_of_Dependents": dependents
    }

    with st.spinner('Evaluating via AI Model...'):
        try:
            # Send POST request to FastAPI backend
            response = requests.post(API_URL, json=payload, timeout=5)

            if response.status_code == 200:
                result = response.json()

                # Display Results Visually
                st.divider()
                st.write("### Evaluation Result")

                if result.get("Is_Eligible"):
                    st.success(f"**Eligible:** {result.get('Message')}", icon="✅")
                    st.balloons()
                else:
                    st.warning(f"**Not Eligible:** {result.get('Message')}", icon="⚠️")

                # Show raw response data in expander for transparency
                with st.expander("View Raw AI Decision Data (Transparency)"):
                    st.json(result)
            else:
                st.error(f"Error from API: {response.status_code} - {response.text}")

        except requests.exceptions.ConnectionError:
            st.error("❌ Failed to connect to the backend API. Please ensure the FastAPI server is running on http://127.0.0.1:8000.")
        except Exception as e:
            st.error(f"❌ An error occurred: {str(e)}")
