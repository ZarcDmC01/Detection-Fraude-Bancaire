from flask import Flask, render_template, request
import joblib
import pandas as pd
 
app = Flask(__name__)
 
# Chargement des artefacts
model = joblib.load('cheval_de_course\cheval_de_course.pkl')
scaler = joblib.load('cheval_de_course\scaler_cheval.pkl')
model_columns = joblib.load('cheval_de_course\columns_cheval.pkl')
 
@app.route('/', methods=['GET', 'POST'])
def home():
    prediction_text = None
    if request.method == 'POST':
        # 1. Récupération des données du formulaire
        data = {
            'step': float(request.form['step']),
            'amount': float(request.form['amount']),
            'oldbalanceOrg': float(request.form['oldbalanceOrg']),
        }
        # Gestion des types (On met 1 dans la colonne sélectionnée, 0 ailleurs)
        selected_type = request.form['type']
        if selected_type == 'type_2':
            data['type_2'] = 1
            data['type_3'] = 0
        else:
            data['type_2'] = 0
            data['type_3'] = 1
 
        # 2. Préparation pour le modèle
        df_input = pd.DataFrame([data])
        # Aligner avec les colonnes de l'entraînement (remplit les autres à 0)
        df_input = df_input.reindex(columns=model_columns, fill_value=0)
        # 3. Scaling et Prédiction
        input_scaled = scaler.transform(df_input)
        pred = model.predict(input_scaled)[0]
        prob = model.predict_proba(input_scaled)[0][1]
 
        # 4. Message de résultat
        status = "⚠️ FRAUDE DÉTECTÉE" if pred == 1 else "✅ TRANSACTION SAINE"
        prediction_text = f"{status} (Probabilité : {prob:.2%})"
 
    return render_template('da.html', prediction_text=prediction_text)
 
if __name__ == "__main__":
    app.run(debug=True, port=5002)