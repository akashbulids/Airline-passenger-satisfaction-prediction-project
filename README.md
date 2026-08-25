                 🚀Airline Passanger Satisfaction Prediction

 An Build The End to End Machine Learning classfication the pradict the Airline Passanger Satisfaction  on based on  Passanger information fight detials and customer feedback and customer rating.

 The project Main goal is First Understand The customer information then pradict the customer Satisfaction 
___________________________________________________________________________________________________
 🎯 Objective

 The Objective of the Project:

 1. Analysis the customer data.
 2. preform the data cleaning and preprocessing.
 3. Explore the dataset features affect the target varible
 4. Detect The Outlier 
 5. Build and Compare The Mutiple  Machine Learning  Classfication Model
 6. Tune The best-Performing Model
 7. Create The preprocessing Pipline
 8. Evaluate Matrix The Model using the classfication
 9. Save the best model 
___________________________________________________________________________________________________
 
 📊 Statistical Hypothesis Testing

 🧪 T-Test

 A t-test was used to compare the means of catagorical variables between two groups.

🎯 Purpose

T-test helps us understand whether a feature has a significant difference between two groups.
________________________________________________________________________________________________

📊 Dataset

The dataset was obtained from Kaggle.

The dataset contains information about airline passengers, including:

1. ID
2. Gender
3. Age
4. Customer Type
5. Type of Travel
6. Class
7. Flight Distance
8. Departure Delay
9.  Arrival Delay
10. Departure and Arrival Time Convenience
11. Ease of Online Booking
12. Check-in Service
13. Online Boarding
14. Gate Location
15. On-board Service
16. Seat Comfort
17. Leg Room Service
18. Cleanliness
19. Food and Drink
20. In-flight Service
21. In-flight Wifi Service
22. In-flight Entertainment
23. Baggage Handling
24. Satisfaction
___________________________________________________________________________________________________
🧠 Machine Learning Workflow

Raw Data
   ↓
Data Cleaning
   ↓
Outlier Treatment
   ↓
Encoding + Scaling
   ↓
Ensemble Model Training
   ↓
Hyperparameter Tuning
   ↓
Model Evaluation
   ↓
Streamlit Dashboard
___________________________________________________________________________________________________
📂 Project Structure

Airline Passanger Satisfaction Prediction/
│
├── README.md
│
├── data/
│   ├── airline_passenger_satisfaction.csv
│   │   └── clean_data.csv
│
├── notebooks/
│   ├── 01_eda.ipynb
│   |── 03_data_preprocessing.ipynb
│   ├── 04_model_training.ipynb
│   
│
├── app/
│   ├── app.py
│ 
│
├── reports/
│   ├── evalution
│   └── eda
│
├── models/
│   ├── rf_model.pkl
│   └── preprocessor.pkl
│
└── requirements.txt
__________________________________________________________________________________________________


⚙️ Data Preprocessing Pipeline

✅ duplicate removal 
✅  missing value imputation 
✅ Detect outlier
✅  categorical encoding  
✅ pipeline serialization


__________________________________________________________________________________________________
🤖 Models Used

Classification Models

Logistic Regression
K-Nearest Neighbors (KNN)
Decision Tree Classifier
Random Forest Classifier
Support Vector Machine (SVM)
AdaBoost Classifier
Gradient Boosting Classifier
__________________________________________________________________________________________________
Final Model

Soft Voting Ensemble

Combines:

Random Forest
for prediction performance.
__________________________________________________________________________________________________
🔍 Hyperparameter Tuning
RandomizedSearchCV
__________________________________________________________________________________________________
📈 Model Evaluation
Evaluation metrics include:

Accuracy
Precision
Recall
F1 Score
ROC-AUC
Confusion Matrix
__________________________________________________________________________________________________
📦 Tech Stack
Languages & Libraries
Python
Pandas
NumPy
Scikit-learn
XGBoost
Matplotlib
Seaborn
Streamlit
Joblib
__________________________________________________________________________________________________
GitHub
https://github.com/akashbulids/Used-Car-Price-Estimation/upload/main


