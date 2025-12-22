🩺 AI-Driven Clinical Triage Chatbot

Hybrid Rule-Based + ML Pre-Triage System

Overview

A deployed AI-based pre-triage system that prioritizes patients for doctor consultation using vital signs and symptoms.
The system classifies cases into Emergency, Urgent, and Non-Urgent categories by combining clinical rule logic with a machine learning risk model.

Designed to support overcrowded OPDs, emergency departments, small clinics, and telemedicine workflows.

Key Features

Vital-sign–based triage (SpO₂, HR, RR, temperature)

Hybrid clinical rules + ML decision engine

ML risk score generation (0–100)

Chatbot-style web interface

Public cloud deployment (Streamlit)

How It Works
User / Assistant → Streamlit UI → Rule Engine → ML Model → Triage Output


Rules ensure deterministic safety thresholds

ML captures multi-parameter risk patterns

Final output prioritizes patients for doctor review

Intended Use

Pre-triage support (not diagnosis)

Patient prioritization in hospitals and clinics

Severity screening in telemedicine

Educational demonstration of healthcare AI systems

Live Demo

🔗 https://ai-triage-chatbot-mafcvuf8fpyvnpvmm5buuk.streamlit.app/

Tech Stack

Python • Scikit-learn • Streamlit • Joblib • GitHub • Streamlit Cloud

Project Structure
app.py
ml_train_and_predict.py
model.joblib
requirements.txt
README.md

Limitations

Uses simulated data

Not clinically validated

Not a diagnostic or treatment tool

Disclaimer

For educational and research purposes only.
Not intended for clinical decision-making without validation.

Author: Akshaya
