import streamlit as st
import pandas as pd
from datetime import date

# MUST be the VERY FIRST Streamlit command
st.set_page_config(
    page_title="My FYP - Intelligent Systems",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🧠 My FYP Application")
st.markdown("### Intelligent Systems Project — Streamlit 1.56.0")

st.divider()

# Sidebar Controls
with st.sidebar:
    st.image("https://via.placeholder.com/150x150/FF4B4B/FFFFFF?text=FYP", width=150)
    st.title("Controls")
    st.divider()
    
    dataset_choice = st.selectbox(
        "Select Dataset",
        ["Sample Medical Data", "Upload Your Own"]
    )
    
    model_choice = st.selectbox(
        "Select Model",
        ["Random Forest", "XGBoost", "SVM"]
    )
    
    if st.button("Reset Session", type="secondary"):
        st.rerun()

# Main Content with Tabs
tab1, tab2, tab3 = st.tabs(["📊 Data Overview", "🔬 Prediction Form", "📈 Results"])

with tab1:
    st.subheader("Dataset Overview")
    st.info("Sample data will be shown here. Later you can load from data/sample.csv")
    
    # Sample DataFrame (you can replace this later)
    sample_df = pd.DataFrame({
        "Patient_ID": [101, 102, 103, 104],
        "Age": [45, 67, 34, 52],
        "Glucose": [120, 180, 95, 140],
        "BMI": [25.6, 32.1, 22.4, 28.7],
        "Risk": ["Low", "High", "Low", "Medium"]
    })
    st.dataframe(sample_df, use_container_width=True)

with tab2:
    st.subheader("Patient Prediction Form")
    
    with st.form("prediction_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            age = st.number_input("Age", min_value=18, max_value=100, value=45)
            glucose = st.number_input("Glucose Level", min_value=50, max_value=300, value=120)
        
        with col2:
            bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=25.0, format="%.1f")
            gender = st.radio("Gender", ["Male", "Female"], horizontal=True)
        
        submitted = st.form_submit_button("🚀 Predict Risk", type="primary")
        
        if submitted:
            # Simple dummy logic (replace with your real model later)
            risk_score = 0.65 if glucose > 140 or bmi > 30 else 0.25
            risk_label = "High Risk" if risk_score > 0.5 else "Low Risk"
            
            st.success(f"Prediction: **{risk_label}** (Probability: {risk_score:.1%})")
            
            # Save to session state
            if "predictions" not in st.session_state:
                st.session_state.predictions = []
            st.session_state.predictions.append({
                "age": age, 
                "glucose": glucose, 
                "bmi": bmi, 
                "risk": risk_label
            })

with tab3:
    st.subheader("Previous Predictions")
    if "predictions" in st.session_state and st.session_state.predictions:
        pred_df = pd.DataFrame(st.session_state.predictions)
        st.dataframe(pred_df, use_container_width=True)
    else:
        st.info("No predictions yet. Use the Prediction Form tab.")

st.caption("Horizon Campus | Wesly Jeyananthan Abisha| 2026")