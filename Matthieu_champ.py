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

import joblib

model = joblib.load('mon_champion/model_fraude_ultime.pkl') 
# scaler_charge = joblib.load('mon_champion/scaler_fraude.joblib')


def run_random_forest2():
    df = pd.read_csv('data/dataset_new_features.csv')

    features = [
        'step', 'amount',
        'oldbalanceOrg', 'newbalanceOrig',
        'oldbalanceDest', 'newbalanceDest',
        'errorBalanceOrig', 'errorBalanceDest',
        'isEmptyingAccount', 'amountOverBalance',
        'type_1', 'type_2', 'type_3', 'type_4',
        'destBalanceWasZero', 'destBalanceUnchanged',
        'isNight',
    ]

    X = df[features]
    y = df['isFraud']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # model = RandomForestClassifier(n_estimators=100, random_state=42)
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


def random_forest_predict2(model, input_data):

    # model = joblib.load('mon_champion\modele_rand_forest1.pkl') 

    # df_input = pd.DataFrame([input_data])

    features = [
        'step', 'amount',
        'oldbalanceOrg', 'newbalanceOrig',
        'oldbalanceDest', 'newbalanceDest',
        'errorBalanceOrig', 'errorBalanceDest',
        'isEmptyingAccount', 'amountOverBalance',
        'type_1', 'type_2', 'type_3', 'type_4',
        'destBalanceWasZero', 'destBalanceUnchanged',
        'isNight',
    ]

    X_input = input_data[features]

    scaler = StandardScaler()
    X_input_scaled = scaler.fit_transform(X_input)

    prediction = model.predict(X_input_scaled)

    # accuracy = accuracy_score(X_input_scaled, prediction)
    # conf_matrix = confusion_matrix(X_input_scaled, prediction)

    # report = classification_report(
    #     X_input_scaled,
    #     prediction,
    #     output_dict=True
    # )

    if (prediction == 1).any(): # precision
        return "🚨 Transaction FRAUDULEUSE", prediction, #accuracy, conf_matrix, report
    else:
        return "✅ Transaction LÉGITIME", prediction, #accuracy, conf_matrix, report


def random_forest_predict3(model, input_data):

    # model = joblib.load('mon_champion\modele_rand_forest1.pkl') 

    # df_input = pd.DataFrame([input_data])

    features = [
        'step',
        'amount',
        'oldbalanceOrg', 'newbalanceOrig',
        'oldbalanceDest', 'newbalanceDest',
        'errorBalanceOrig', 'errorBalanceDest',
        'isEmptyingAccount', 'amountOverBalance',
        'type_1', 'type_2', 'type_3', 'type_4',
        'destBalanceWasZero', 'destBalanceUnchanged',
        'isNight',
    ]

    # 🔒 S'assurer que c'est un DataFrame
    if not isinstance(input_data, pd.DataFrame):
        input_data = pd.DataFrame(input_data, columns=features)

    X_input = input_data[features]

    scaler = StandardScaler()
    X_input_scaled = scaler.fit_transform(X_input)

    prediction = model.predict(X_input_scaled)

    # accuracy = accuracy_score(X_input_scaled, prediction)
    # conf_matrix = confusion_matrix(X_input_scaled, prediction)

    # report = classification_report(
    #     X_input_scaled,
    #     prediction,
    #     output_dict=True
    # )

    if (prediction == 1).any(): # precision
        return "🚨 Transaction FRAUDULEUSE", prediction, #accuracy, conf_matrix, report
    else:
        return "✅ Transaction LÉGITIME", prediction, #accuracy, conf_matrix, report