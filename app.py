import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Credit Card Default Risk Prediction",
    page_icon="💳",
    layout="wide"
)

model = joblib.load("fraud_detection_model.pkl")


st.markdown("""
<style>
.main-title {
    font-size: 38px;
    font-weight: 700;
    text-align: center;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: #666;
    margin-bottom: 30px;
}

.section {
    font-size: 24px;
    font-weight: 600;
    margin-top: 20px;
}

.result-box {
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    margin-top: 25px;
}

.footer {
    text-align: center;
    color: #777;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="main-title">💳 Credit Card Default Risk Prediction</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Machine Learning based Credit Risk Assessment using Random Forest</div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown(
    '<div class="section">👤 Customer Information</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    limit_bal = st.number_input(
        "Credit Limit",
        min_value=0.0,
        value=50000.0,
        step=1000.0
    )

with col2:
    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        value=30
    )

with col3:
    sex = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

col1, col2 = st.columns(2)

with col1:
    education = st.selectbox(
        "Education",
        [
            "Graduate School",
            "University",
            "High School",
            "Others"
        ]
    )

with col2:
    marriage = st.selectbox(
        "Marital Status",
        [
            "Married",
            "Single",
            "Others"
        ]
    )

st.markdown(
    '<div class="section">📊 Repayment History</div>',
    unsafe_allow_html=True
)

st.info(
    "Enter the repayment status for the previous six months. "
    "Higher positive values indicate greater payment delays."
)

col1, col2, col3 = st.columns(3)

payment_values = [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8]

with col1:
    pay_0 = st.selectbox("September Payment Status", payment_values)
    pay_2 = st.selectbox("August Payment Status", payment_values)

with col2:
    pay_3 = st.selectbox("July Payment Status", payment_values)
    pay_4 = st.selectbox("June Payment Status", payment_values)

with col3:
    pay_5 = st.selectbox("May Payment Status", payment_values)
    pay_6 = st.selectbox("April Payment Status", payment_values)


st.markdown(
    '<div class="section">💰 Bill Amounts</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    bill_amt1 = st.number_input("September Bill", value=50000.0)
    bill_amt2 = st.number_input("August Bill", value=50000.0)

with col2:
    bill_amt3 = st.number_input("July Bill", value=50000.0)
    bill_amt4 = st.number_input("June Bill", value=50000.0)

with col3:
    bill_amt5 = st.number_input("May Bill", value=50000.0)
    bill_amt6 = st.number_input("April Bill", value=50000.0)


st.markdown(
    '<div class="section">💵 Previous Payments</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    pay_amt1 = st.number_input("September Payment", value=5000.0)
    pay_amt2 = st.number_input("August Payment", value=5000.0)

with col2:
    pay_amt3 = st.number_input("July Payment", value=5000.0)
    pay_amt4 = st.number_input("June Payment", value=5000.0)

with col3:
    pay_amt5 = st.number_input("May Payment", value=5000.0)
    pay_amt6 = st.number_input("April Payment", value=5000.0)


st.divider()

predict_button = st.button(
    "🔍 Predict Default Risk",
    use_container_width=True
)


if predict_button:

    if sex == "Female":
        sex_value = 0
    else:
        sex_value = 1

    education_map = {
        "Graduate School": 1,
        "University": 2,
        "High School": 3,
        "Others": 4
    }

    marriage_map = {
        "Married": 1,
        "Single": 2,
        "Others": 3
    }

    education_value = education_map[education]
    marriage_value = marriage_map[marriage]

    input_data = pd.DataFrame({
        "LIMIT_BAL": [limit_bal],
        "SEX": [sex_value],
        "EDUCATION": [education_value],
        "MARRIAGE": [marriage_value],
        "AGE": [age],
        "PAY_0": [pay_0],
        "PAY_2": [pay_2],
        "PAY_3": [pay_3],
        "PAY_4": [pay_4],
        "PAY_5": [pay_5],
        "PAY_6": [pay_6],
        "BILL_AMT1": [bill_amt1],
        "BILL_AMT2": [bill_amt2],
        "BILL_AMT3": [bill_amt3],
        "BILL_AMT4": [bill_amt4],
        "BILL_AMT5": [bill_amt5],
        "BILL_AMT6": [bill_amt6],
        "PAY_AMT1": [pay_amt1],
        "PAY_AMT2": [pay_amt2],
        "PAY_AMT3": [pay_amt3],
        "PAY_AMT4": [pay_amt4],
        "PAY_AMT5": [pay_amt5],
        "PAY_AMT6": [pay_amt6]
    })

    bill_cols = [
        "BILL_AMT1",
        "BILL_AMT2",
        "BILL_AMT3",
        "BILL_AMT4",
        "BILL_AMT5",
        "BILL_AMT6"
    ]

    pay_amt_cols = [
        "PAY_AMT1",
        "PAY_AMT2",
        "PAY_AMT3",
        "PAY_AMT4",
        "PAY_AMT5",
        "PAY_AMT6"
    ]

    pay_cols = [
        "PAY_0",
        "PAY_2",
        "PAY_3",
        "PAY_4",
        "PAY_5",
        "PAY_6"
    ]

    input_data["TOTAL_BILL"] = input_data[bill_cols].sum(axis=1)

    input_data["TOTAL_PAYMENT"] = input_data[pay_amt_cols].sum(axis=1)

    input_data["AVG_PAYMENT"] = input_data[pay_amt_cols].mean(axis=1)

    input_data["TOTAL_PAY_DELAY"] = input_data[pay_cols].sum(axis=1)

    input_data["MAX_PAY_DELAY"] = input_data[pay_cols].max(axis=1)

    input_data["NUM_DELAYED_MONTHS"] = (
        input_data[pay_cols] > 0
    ).sum(axis=1)

    input_data["AVG_PAY_DELAY"] = input_data[pay_cols].mean(axis=1)

    input_data["AVG_BILL"] = input_data[bill_cols].mean(axis=1)

    input_data["MAX_BILL"] = input_data[bill_cols].max(axis=1)

    input_data["PAYMENT_TO_BILL_RATIO"] = (
        input_data["TOTAL_PAYMENT"] /
        (input_data["TOTAL_BILL"].abs() + 1)
    )

    input_data["CREDIT_UTILIZATION"] = (
        input_data["BILL_AMT1"] /
        (input_data["LIMIT_BAL"] + 1)
    )

    input_data["AVG_CREDIT_UTILIZATION"] = (
        input_data["AVG_BILL"] /
        (input_data["LIMIT_BAL"] + 1)
    )

    input_data["PAYMENT_STD"] = (
        input_data[pay_amt_cols].std(axis=1)
    )

    input_data["ZERO_PAYMENT_MONTHS"] = (
        input_data[pay_amt_cols] == 0
    ).sum(axis=1)

    input_data["BILL_CHANGE_1M"] = (
        input_data["BILL_AMT1"] -
        input_data["BILL_AMT2"]
    )

    input_data["EDUCATION"] = input_data["EDUCATION"].replace({
        0: 4,
        5: 4,
        6: 4
    })

    input_data["MARRIAGE"] = input_data["MARRIAGE"].replace({
        0: 3
    })

    input_data = pd.get_dummies(
        input_data,
        columns=["EDUCATION", "MARRIAGE"],
        drop_first=True
    )

    input_data = input_data.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0][1]

    st.divider()

    st.subheader("Prediction Result")

    if prediction == 1:

        st.error("⚠️ HIGH DEFAULT RISK")

        st.markdown(
            f"""
            <div class="result-box">
                <h2>Customer is likely to default</h2>
                <h3>Default Probability: {probability:.2%}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.success("✅ LOW DEFAULT RISK")

        st.markdown(
            f"""
            <div class="result-box">
                <h2>Customer is unlikely to default</h2>
                <h3>Default Probability: {probability:.2%}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.progress(float(probability))

    st.caption(
        "Prediction generated using the trained Random Forest model."
    )


st.markdown(
    """
    <div class="footer">
    Credit Card Default Risk Prediction System | Random Forest
    </div>
    """,
    unsafe_allow_html=True
)

