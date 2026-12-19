import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Student Result Predictor", page_icon="🎓")

@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

model = load_model()

FEATURES = ['attendance_pct', 'study_hours_week', 'assignment_avg', 'mid_exam_mark', 'lab_hours_week', 'part_time_job', 'internet_access', 'distance_km', 'al_stream', 'sleep_hours']
NUM = {'attendance_pct': (35.0, 100.0, 78.3), 'study_hours_week': (1.1, 33.1, 9.2), 'assignment_avg': (8.6, 100.0, 62.95), 'mid_exam_mark': (7.0, 100.0, 55.0), 'lab_hours_week': (0.0, 14.5, 6.0), 'distance_km': (1.0, 80.0, 13.1), 'sleep_hours': (4.0, 10.0, 6.8)}   # column: (min, max, default)
CAT = {'part_time_job': ['Yes', 'No'], 'internet_access': ['Yes', 'No'], 'al_stream': ['Technology', 'Commerce', 'Arts', 'Biological Science', 'Physical Science']}   # column: allowed categories

st.title("🎓 Student Pass/Fail Predictor")
st.write("Enter the student's details and click Predict.")

inputs = {}
for col in FEATURES:
    label = col.replace("_", " ").title()
    if col in CAT:
        inputs[col] = st.selectbox(label, CAT[col])
    else:
        lo, hi, default = NUM[col]
        inputs[col] = st.number_input(label, min_value=lo, max_value=hi, value=default)

if st.button("Predict"):
    row = pd.DataFrame([inputs], columns=FEATURES)
    pred = int(model.predict(row)[0])
    p_pass = float(model.predict_proba(row)[0][list(model.classes_).index(1)])

    if pred == 1:
        st.success("Prediction: PASS")
    else:
        st.error("Prediction: FAIL")
    st.metric("Probability of passing", f"{p_pass:.1%}")
