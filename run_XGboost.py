import joblib 
from xgboost import XGBClassifier

import pandas as pd
from imblearn.pipeline import Pipeline
from imblearn.over_sampling import SMOTE
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, f1_score, recall_score, precision_score

model_charge = joblib.load('modeleXGboost\modele_fraude_xgboost.pkl') 
scaler_charge = joblib.load('modeleXGboost\scaler_fraude.joblib')


def run_XGBoost():

    df = pd.read_csv("data\dataset_final.csv", sep = "," ,
                decimal= ",",  
                 engine="python",
                 encoding="utf-8-sig")
    
    # le = LabelEncoder()
    # df['type'] = le.fit_transform(df['type'])

    # print(df['type'].unique())


    X = df[["type", "amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest", "newbalanceDest", "tranches_horaires"]]
    y = df[["isFraud"]]

    #le train_test_split
    X_train, X_test, y_train,  y_test = train_test_split(X,y, test_size= 0.2, random_state=42, stratify = y )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # # 2. Entraîner XGB
    ratio = len(y_train[y_train==0]) / len(y_train[y_train==1])
    xgb = XGBClassifier(scale_pos_weight=ratio)
    Post_training_Model = xgb.fit(X_train_scaled, y_train)

    # # 3. Comparer les F1-Scores sur le TEST
 
    # Prédictions sur les deux sets
    y_train_pred = xgb.predict(X_train_scaled)
    y_test_pred = xgb.predict(X_test_scaled)

    accuracy = accuracy_score(y_test, y_test_pred)
    conf_matrix = confusion_matrix(y_test, y_test_pred)
    F1_score = f1_score(y_test, xgb.predict(X_test_scaled))

    report = classification_report(
        y_test,
        y_test_pred,
        output_dict=True
    )
    # print("[=== Module Espion ===]")
    # for nom, valeur in locals().items():
    #     print(f"{nom} = {valeur}")
    # print("[=== Fin Espion ===]")
    return accuracy, conf_matrix, report, F1_score, Post_training_Model


def XGBoost_predict(model, input_data):
    # df_input = pd.DataFrame([input_data])

    features = [
        'type', 'step', 'amount',
        'oldbalanceOrg', 'newbalanceOrig',
        'oldbalanceDest', 'newbalanceDest'
    ]

    y = input_data["isFraud"]

    # X_input = df_input[features]
    X_input = input_data[features].copy()

    # scaler = StandardScaler()
    # X_input_scaled = scaler.fit_transform(X_input)

    
    # Conversion forcée en numérique
    X_input = X_input.apply(pd.to_numeric, errors='coerce')

    prediction = model.predict(X_input)
    print("Predictions:", prediction)

    # recall = recall_score(y, prediction)

    # print("[=== Module Espion ===]")
    # for nom, valeur in locals().items():
    #     print(f"{nom} = {valeur}")
    # print("[=== Fin Espion ===]")

    if (prediction == 1).any(): # precision
        return "🚨 Transaction FRAUDULEUSE", prediction,
    else:
        return "✅ Transaction LÉGITIME", prediction,
    

    # Faire une sortie des false positif et un affichage qui permet de faire la confirmation.
    #si le renvoie est prédiction = 1 -> faire une fetchall sur la bdd pour afficher les transactions frauduleuses similaires.