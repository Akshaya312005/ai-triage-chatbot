# streamlit_app.py (Chatbot Version)
import streamlit as st
import pandas as pd
from triage_rules import triage_rule
from ml_train_and_predict import load_model, get_risk_score

st.set_page_config(page_title="AI Triage Chatbot", layout="centered")

st.title("AI Clinical Triage Chatbot (Prototype)")

# Initialize session state
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.answers = {}

# Questions ordered in sequence
questions = [
    ("age", "What is your age (years)?", "number"),
    ("hr", "What is your heart rate (bpm)?", "number"),
    ("spo2", "What is your SpO₂ (%)?", "number"),
    ("temp_c", "What is your temperature (°C)?", "number_float"),
    ("rr", "What is your respiratory rate (/min)?", "number"),
    ("chest_pain", "Are you experiencing chest pain?", "yesno"),
    ("breathlessness", "Are you having breathlessness?", "yesno"),
    ("comorbidity", "Do you have any comorbidities (diabetes/HTN/COPD)?", "yesno")
]

# Display previous chat messages
st.subheader("Chat")
for key, val in st.session_state.answers.items():
    st.markdown(f"**You:** {val}")
    qtext = next(q[1] for q in questions if q[0] == key)
    st.markdown(f"**Bot:** {qtext}")

# Current step
if st.session_state.step < len(questions):
    q_key, q_text, q_type = questions[st.session_state.step]
    st.markdown(f"**Bot:** {q_text}")

    # Input types
    if q_type == "number":
        user_input = st.number_input("Your answer:", step=1, format="%d")
    elif q_type == "number_float":
        user_input = st.number_input("Your answer:", step=1.0, format="%.1f")
    elif q_type == "yesno":
        user_input = st.selectbox("Your answer:", ["No", "Yes"])

    if st.button("Next"):
        st.session_state.answers[q_key] = user_input
        st.session_state.step += 1
        st.rerun()

else:
    # All answers collected — run triage + ML
    st.subheader("Final Assessment")

    a = st.session_state.answers
    chest_pain_i = 1 if a["chest_pain"] == "Yes" else 0
    breathlessness_i = 1 if a["breathlessness"] == "Yes" else 0
    comorbidity_i = 1 if a["comorbidity"] == "Yes" else 0

    triage_level, reasons = triage_rule(
        age=int(a["age"]),
        hr=int(a["hr"]),
        spo2=int(a["spo2"]),
        temp_c=float(a["temp_c"]),
        rr=int(a["rr"]),
        chest_pain=chest_pain_i,
        breathlessness=breathlessness_i,
        comorbidity=comorbidity_i
    )

    model = load_model()
    sample = {
        "age": int(a["age"]),
        "hr": int(a["hr"]),
        "spo2": int(a["spo2"]),
        "temp_c": float(a["temp_c"]),
        "rr": int(a["rr"]),
        "chest_pain": chest_pain_i,
        "breathlessness": breathlessness_i,
        "comorbidity": comorbidity_i
    }

    risk_score = get_risk_score(model, sample)

    st.markdown(f"### **Triage Level: {triage_level}**")
    st.markdown(f"### **Risk Score: {risk_score:.1f} / 100**")

    st.markdown("#### **Reasons:**")
    for r in reasons:
        st.write("- " + r)

    st.markdown("#### Recommendation")
    if triage_level == "Emergency" or risk_score > 70:
        st.error("High risk ― seek urgent medical attention.")
    elif triage_level == "Urgent" or risk_score > 40:
        st.warning("Urgent ― consult a clinician soon.")
    else:
        st.success("Low/Priority ― can monitor at home.")

    if st.button("Restart Chat"):
        st.session_state.step = 0
        st.session_state.answers = {}
        st.rerun()
