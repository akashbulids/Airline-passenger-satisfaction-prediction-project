
## 🚀 Airline Passenger Satisfaction Prediction

Machine Learning project to predict **airline passenger satisfaction** based on passenger information, flight details, and customer service ratings.

---

## 🎯 Objective

* Analyze passenger data
* Clean and preprocess the data
* Perform EDA
* Detect outliers
* Perform hypothesis testing
* Train multiple ML models
* Compare model performance
* Tune the best model
* Save the model and preprocessing pipeline
* Deploy using Streamlit

---

## 📊 Dataset

The dataset was obtained from **Kaggle**.

**Features:**

* ID
* Gender
* Age
* Customer Type
* Type of Travel
* Class
* Flight Distance
* Departure Delay
* Arrival Delay
* Service Ratings
* Satisfaction

**Target:** `Satisfaction`

* Satisfied
* Neutral or Dissatisfied

---

## 🔄 Machine Learning Workflow

```text
Raw Data
   ↓
Data Cleaning
   ↓
EDA
   ↓
Outlier Detection
   ↓
Preprocessing
   ↓
Model Training
   ↓
Model Comparison
   ↓
Hyperparameter Tuning
   ↓
Evaluation
   ↓
Save Model
   ↓
Streamlit
```

---

## 🧹 Data Preprocessing

* Remove duplicates
* Handle missing values
* Detect outliers
* Encode categorical features
* Scale numerical features
* Create preprocessing pipeline

---

## 📊 Exploratory Data Analysis

Performed analysis on:

* Passenger demographics
* Flight details
* Flight delays
* Customer ratings
* Passenger satisfaction

**Libraries:**

* Pandas
* Matplotlib
* Seaborn

---

## 🧪 Statistical Hypothesis Testing

### T-Test

A t-test was used to compare numerical feature means between:

* Satisfied passengers
* Neutral/Dissatisfied passengers

---

## 🤖 Models Used

* Logistic Regression
* KNN
* Decision Tree
* Random Forest
* SVM
* AdaBoost
* Gradient Boosting

---

## 🏆 Final Model

**Random Forest Classifier**

Tuned parameters:

```text
n_estimators = 200
max_depth = 10
min_samples_leaf = 2
min_samples_split = 5
class_weight = "balanced"
random_state = 42
```

---

## 📈 Model Evaluation

Metrics used:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC
* Confusion Matrix

**Results:**

* Accuracy: **95%**
* ROC-AUC: **0.961**
* Neutral/Dissatisfied F1: **0.95**
* Satisfied F1: **0.94**

---

## 💾 Model Saving

The model and preprocessing pipeline were saved using **Joblib**.

```text
models/
├── rf_model.pkl
└── preprocessor.pkl
```

---

## 🌐 Streamlit Deployment

The trained model was deployed using **Streamlit**.

```text
User Input
    ↓
Preprocessor
    ↓
Random Forest Model
    ↓
Prediction
    ↓
Passenger Satisfaction
```

---

## 📁 Project Structure

```text
Airline-Passenger-Satisfaction-Prediction/
│
├── README.md
├── requirements.txt
│
├── data/
│   ├── airline_passenger_satisfaction.csv
│   └── clean_data.csv
│
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 03_data_preprocessing.ipynb
│   └── 04_model_training.ipynb
│
├── app/
│   └── app.py
│
├── models/
│   ├── rf_model.pkl
│   └── preprocessor.pkl
│
└── reports/
    ├── eda/
    └── evaluation/
```

---

## 🛠️ Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* XGBoost
* Streamlit
* Joblib

---

## 💼 Business Use

This project can help airlines:

* Identify dissatisfied passengers
* Understand customer needs
* Improve services
* Improve passenger experience
* Make data-driven decisions

---

## 🔮 Future Improvements

* SHAP Explainability
* Feature Importance
* XGBoost Optimization

* Real-Time API
* Cloud Deployment

---

## 👨‍💻 Author

**Akash**

Data Science & Machine Learning Enthusiast
