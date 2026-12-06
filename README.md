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
├── Credit Card Fraud Detection/
│   ├── api.py
│   ├── app.py
│   ├── fraud_detection_model.pkl
│   └── requirements.txt
│
└── README.md

Note: The original "creditcard.csv" dataset is downloaded separately from Kaggle.

📊 Dataset

The dataset used in this project was obtained from Kaggle.

Dataset Source: "Credit Card Fraud Detection Dataset – Kaggle" (https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

Dataset Download Instructions

1. Open the Kaggle dataset link.
2. Sign in to your Kaggle account.
3. Download the dataset.
4. Extract the downloaded file.
5. Place "creditcard.csv" inside the "Credit Card Fraud Detection" project folder.

Note: The original dataset is approximately 143 MB and is not included in this GitHub repository because of upload size limitations.

⚙️ Project Components

1. Machine Learning Model

A trained Machine Learning model is used to predict whether a credit card transaction is potentially fraudulent or legitimate.

2. FastAPI Backend

FastAPI is used to create API endpoints that allow applications to send transaction details and receive prediction results.

3. Streamlit Frontend

Streamlit provides an interactive interface where users can enter transaction details and view prediction results.

🚀 How to Run the Project

Step 1: Clone the Repository

git clone https://github.com/jyothi0812/credit-card-fraud-detection.git

Step 2: Navigate to the Project Folder

cd credit-card-fraud-detection
cd "Credit Card Fraud Detection"

Step 3: Install Required Libraries

pip install -r requirements.txt

Step 4: Run the FastAPI Application

uvicorn api:app --reload

Open the API documentation in your browser:

http://127.0.0.1:8000/docs

Step 5: Run the Streamlit Application

Open another terminal and execute:

streamlit run app.py

📈 Expected Output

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

  Live App:
  https://credit-card-fraud-detection-nkxys7buhqz7jgc5twaytk.streamlit.app

👩‍💻 About Me

Jyothi Tanneeru

Aspiring Data Scientist | AI/ML Enthusiast

I am passionate about Data Science, Artificial Intelligence, and Machine Learning. I enjoy working on real-world problems using Python, Machine Learning algorithms, and AI technologies.

Areas of Interest

- Data Science
- Machine Learning
- Artificial Intelligence
- Deep Learning
- Predictive Analytics
- Generative AI

Technical Skills

- Python
- SQL
- Machine Learning
- Statistics
- Exploratory Data Analysis
- FastAPI
- Streamlit

⭐ Always learning and building projects to solve real-world problems.

---

Thank you for visiting my project!
