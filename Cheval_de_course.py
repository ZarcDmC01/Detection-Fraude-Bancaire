import joblib
import pandas as pd
 
# Chargement des outils
model = joblib.load('cheval_de_course\cheval_de_course.pkl')
scaler = joblib.load('cheval_de_course\scaler_cheval.pkl')
model_columns = joblib.load('cheval_de_course\columns_cheval.pkl')

def predict_fraud(data_dict):
    """
    data_dict : dictionnaire contenant les valeurs saisies dans l'interface
    Ex: {'step': 1, 'amount': 5000, 'oldbalanceOrg': 10000, 'type_2': 1, 'type_3': 0}
    """
    # 1. Création du DataFrame et alignement des colonnes
    df_input = pd.DataFrame([data_dict])
    df_input = df_input.reindex(columns=model_columns, fill_value=0)
   
    # 2. Scaling
    input_scaled = scaler.transform(df_input)
   
    # 3. Prédiction
    prediction = model.predict(input_scaled)
    probability = model.predict_proba(input_scaled)[:, 1]
   
    return "FRAUDE" if prediction[0] == 1 else "SAIN", probability[0]