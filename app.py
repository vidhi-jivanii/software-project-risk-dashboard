import streamlit as st

st.set_page_config(page_title="Software Project Risk Dashboard")

st.title("Software Project Failure Risk Assessment")

st.write("Evaluate technical and organisational project risks.")

# Technical Factors
requirements = st.slider("Requirements Instability", 1, 5, 3)
testing = st.slider("Testing Quality", 1, 5, 3)
integration = st.slider("Integration Complexity", 1, 5, 3)

# Organisational Factors
communication = st.slider("Stakeholder Communication", 1, 5, 3)
leadership = st.slider("Leadership Effectiveness", 1, 5, 3)
planning = st.slider("Project Planning", 1, 5, 3)

# Risk Calculation
risk_score = (
    requirements +
    testing +
    integration +
    communication +
    leadership +
    planning
)

st.subheader("Project Risk Score")

if risk_score <= 12:
    st.success("Low Risk Project")
elif risk_score <= 20:
    st.warning("Medium Risk Project")
else:
    st.error("High Risk Project")

# Recommendations
st.subheader("Recommendations")

if requirements > 3:
    st.write("- Improve requirements management")

if communication > 3:
    st.write("- Increase stakeholder communication")

if integration > 3:
    st.write("- Conduct integration risk assessment")

if testing > 3:
    st.write("- Strengthen testing practices")

if planning > 3:
    st.write("- Improve project planning")