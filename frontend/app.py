import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Attrition Dashboard", layout="wide")

# =========================
# CSS Styling
# =========================
st.markdown("""
<style>
.section {
    background-color: #ffffff;
    padding: 20px;
    border-radius: 10px;
    margin-bottom: 25px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}
.header {
    font-size: 28px;
    font-weight: 700;
    color: #1f4e79;
}
.subtext {
    color: #555;
    margin-bottom: 10px;
}
.result-box {
    padding: 15px;
    border-radius: 8px;
    font-size: 18px;
    font-weight: 600;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# =========================
# Header
# =========================
st.markdown('<div class="header">Employee Attrition Prediction System</div>', unsafe_allow_html=True)
st.markdown('<div class="subtext">End-to-End Machine Learning Application using FastAPI & Streamlit</div>', unsafe_allow_html=True)

st.markdown("---")

# =========================
# TRAIN
# =========================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.subheader("1. Train Model")

train_file = st.file_uploader("Upload Training Dataset (CSV)", type=["csv"])

if st.button("Train Model"):
    if train_file:
        files = {"file": train_file.getvalue()}
        res = requests.post(f"{BASE_URL}/train", files=files)
        st.success(res.json())
    else:
        st.warning("Please upload a file")

st.markdown('</div>', unsafe_allow_html=True)

# =========================
# TEST
# =========================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.subheader("2. Test Model")

test_file = st.file_uploader("Upload Test Dataset (CSV)", type=["csv"], key="test")

if st.button("Test Model"):
    if test_file:
        files = {"file": test_file.getvalue()}
        res = requests.post(f"{BASE_URL}/test", files=files)
        st.info(res.json())
    else:
        st.warning("Please upload a file")

st.markdown('</div>', unsafe_allow_html=True)

# =========================
# SINGLE PREDICTION (Balanced Layout)
# =========================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.subheader("3. Single Employee Prediction")

st.write("Enter employee details")

col1, col2, col3 = st.columns(3)

# -------- Column 1 --------
with col1:
    st.markdown("**Personal Information**")
    Age = st.number_input("Age", 18, 60, 30)
    Gender = st.selectbox("Gender", ["Male", "Female"])
    MaritalStatus = st.selectbox("Marital Status", ["Single", "Married", "Divorced"])
    DistanceFromHome = st.number_input("Distance From Home", 1, 50, 5)
    Education = st.selectbox("Education Level", [1,2,3,4,5])
    EducationField = st.selectbox(
        "Education Field",
        ["Life Sciences","Medical","Marketing","Technical Degree","Human Resources","Other"]
    )

# -------- Column 2 --------
with col2:
    st.markdown("**Job Details**")
    Department = st.selectbox(
        "Department",
        ["Sales","Research & Development","Human Resources"]
    )
    JobRole = st.selectbox(
        "Job Role",
        ["Sales Executive","Research Scientist","Laboratory Technician",
         "Manufacturing Director","Healthcare Representative",
         "Manager","Sales Representative","Research Director","Human Resources"]
    )
    JobLevel = st.selectbox("Job Level",[1,2,3,4,5])
    BusinessTravel = st.selectbox(
        "Business Travel",
        ["Travel_Rarely","Travel_Frequently","Non-Travel"]
    )
    OverTime = st.selectbox("OverTime",["Yes","No"])

# -------- Column 3 --------
with col3:
    st.markdown("**Work Experience & Satisfaction**")
    MonthlyIncome = st.number_input("Monthly Income", value=5000)
    PercentSalaryHike = st.number_input("Percent Salary Hike", 10, 30, 15)
    StockOptionLevel = st.selectbox("Stock Option Level",[0,1,2,3])
    TotalWorkingYears = st.number_input("Total Working Years",0,40,5)
    YearsAtCompany = st.number_input("Years At Company",0,40,3)
    YearsInCurrentRole = st.number_input("Years In Current Role",0,20,2)
    YearsWithCurrManager = st.number_input("Years With Manager",0,20,2)
    JobSatisfaction = st.selectbox("Job Satisfaction",[1,2,3,4])
    EnvironmentSatisfaction = st.selectbox("Environment Satisfaction",[1,2,3,4])
    WorkLifeBalance = st.selectbox("Work Life Balance",[1,2,3,4])

st.markdown("")

# Centered Predict Button
predict_col1, predict_col2, predict_col3 = st.columns([1,2,1])
with predict_col2:
    predict_clicked = st.button("Predict Attrition", use_container_width=True)

if predict_clicked:
    data = {
        "Age": Age,
        "Gender": Gender,
        "MaritalStatus": MaritalStatus,
        "Education": Education,
        "EducationField": EducationField,
        "DistanceFromHome": DistanceFromHome,
        "JobRole": JobRole,
        "JobLevel": JobLevel,
        "Department": Department,
        "BusinessTravel": BusinessTravel,
        "MonthlyIncome": MonthlyIncome,
        "PercentSalaryHike": PercentSalaryHike,
        "StockOptionLevel": StockOptionLevel,
        "TotalWorkingYears": TotalWorkingYears,
        "YearsAtCompany": YearsAtCompany,
        "YearsInCurrentRole": YearsInCurrentRole,
        "YearsWithCurrManager": YearsWithCurrManager,
        "JobSatisfaction": JobSatisfaction,
        "EnvironmentSatisfaction": EnvironmentSatisfaction,
        "WorkLifeBalance": WorkLifeBalance,
        "OverTime": OverTime
    }

    try:
        res = requests.post(f"{BASE_URL}/predict", json=data)
        result = res.json()

        if "prediction" in result:
            if result["prediction"] == 1:
                st.error("High Risk: Employee likely to leave")
            else:
                st.success("Low Risk: Employee likely to stay")
        else:
            st.error(result)
    except:
        st.error("Backend not running")

st.markdown('</div>', unsafe_allow_html=True)

# =========================
# ABOUT PROJECT (Information Section)
# =========================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.subheader("About This Project")

st.write("""
**Employee Attrition Prediction System**

This is an end-to-end Machine Learning web application developed for an industry-level internship.

### Features
- Upload dataset and train model
- Test model and view accuracy
- Predict attrition for individual employees
- Interactive dashboard interface

### Tech Stack
- Python
- Scikit-learn (Random Forest)
- FastAPI (Backend)
- Streamlit (Frontend)

### Business Value
Helps HR teams identify employees at risk of leaving and take preventive actions to improve retention.
""")

st.markdown('</div>', unsafe_allow_html=True)
