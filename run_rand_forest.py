import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

from smoth import SMOTHy
from imblearn.over_sampling import SMOTE

from GridSearch import GridS
from sklearn.model_selection import GridSearchCV
# import numpy as np
from sklearn.neighbors import KNeighborsClassifier


def run_random_forest():
    df = pd.read_csv('dataset_final_with_step 1.csv')

    features = [
        'type', 'step', 'amount',
        'oldbalanceOrg', 'newbalanceOrig',
        'oldbalanceDest', 'newbalanceDest'
    ]

    X = df[features]
    y = df['isFraud']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    x_train_smoth, y_train_smoth = SMOTHy(X_train, y_train)
    Post_training_Model = model.fit(x_train_smoth, y_train_smoth)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)

    report = classification_report(
        y_test,
        y_pred,
        output_dict=True
    )

    return accuracy, conf_matrix, report, Post_training_Model


def random_forest_predict(model, input_data):
    # df_input = pd.DataFrame([input_data])

    features = [
        'type', 'step', 'amount',
        'oldbalanceOrg', 'newbalanceOrig',
        'oldbalanceDest', 'newbalanceDest'
    ]

    X_input = input_data[features]

    scaler = StandardScaler()
    X_input_scaled = scaler.fit_transform(X_input)

    prediction = model.predict(X_input_scaled)

    return prediction[0]