# AI Clinical Triage Chatbot (Prototype)

Hybrid rule-based triage + ML risk predictor demo built with Python and Streamlit.

## How to run locally
1. Activate venv:
   .\venv\Scripts\Activate.ps1
2. Install requirements:
   pip install -r requirements.txt
3. Ensure `risk_model.joblib` exists (or run training).
4. Run:
   streamlit run streamlit_app.py

## Notes
- Prototype trained on synthetic data. Requires clinical validation before real use.
- Do not upload any real patient data to this public repo.
