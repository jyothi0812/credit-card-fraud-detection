💳 Credit Card Fraud Detection Using Machine Learning

📌 Project Overview

Credit Card Fraud Detection is a Machine Learning project designed to identify potentially fraudulent credit card transactions.

The main objective of this project is to distinguish between legitimate transactions and fraudulent transactions using a trained Machine Learning model.

This project integrates Python, Machine Learning, FastAPI, and Streamlit to provide a user-friendly fraud detection application.

🎯 Project Objectives

- Detect fraudulent credit card transactions.
- Classify transactions as legitimate or fraudulent.
- Use a trained Machine Learning model to make predictions.
- Build an API using FastAPI.
- Develop an interactive user interface using Streamlit.

🛠️ Technologies Used

- Python
- Machine Learning
- Pandas
- NumPy
- Scikit-learn
- FastAPI
- Streamlit
- Joblib / Pickle (model loading, depending on implementation)

📂 Project Structure

Credit-Card-Fraud-Detection/
│
├── api.py
├── app.py
├── creditcard.csv
├── fraud_detection_model.pkl
├── requirements.txt
└── README.md

⚙️ Project Components

1. Machine Learning Model

A trained Machine Learning model is used to predict whether a credit card transaction is potentially fraudulent or legitimate.

2. FastAPI Backend

FastAPI is used to create API endpoints that allow applications to send transaction details and receive prediction results.

3. Streamlit Frontend

Streamlit provides an interactive interface where users can enter transaction details and view prediction results.

🚀 How to Run the Project

Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Navigate to the Project Folder

cd credit-card-fraud-detection

Step 3: Install Required Libraries

pip install -r requirements.txt

Step 4: Run the FastAPI Application

uvicorn api:app --reload

Open the API documentation in your browser:

http://127.0.0.1:8000/docs

Step 5: Run the Streamlit Application

Open another terminal and execute:

streamlit run app.py

📊 Expected Output

The application predicts whether a transaction is:

- Legitimate Transaction
- Fraudulent Transaction

The prediction depends on the input transaction details and the trained model.

💡 Key Learning Outcomes

- Understanding Machine Learning classification problems.
- Working with credit card transaction datasets.
- Loading and using a trained ML model.
- Creating REST APIs using FastAPI.
- Developing interactive applications using Streamlit.
- Integrating Machine Learning models with frontend and backend applications.

🔮 Future Improvements

- Improve model performance.
- Add more evaluation metrics and visualizations.
- Deploy the application to a cloud platform.
- Enhance the user interface.
- Implement real-time fraud detection.

👩‍💻 Author

Jyothi Tanneeru

Aspiring Data Analyst | Machine Learning Enthusiast

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback.