from flask import Flask, flash, render_template, request, redirect, url_for, session
# from flask_cors import CORS # [FLASK]
# from sklearn.conftest import wraps
from functools import wraps

from werkzeug.exceptions import abort
from werkzeug.security import generate_password_hash, check_password_hash
# from sklearn.ensemble import RandomForestClassifier


import sqlite3
from Conn import Conn

from fraude import get_random_transaction2
from run_rand_forest import run_random_forest, random_forest_predict
from run_XGboost import run_XGBoost, XGBoost_predict
from Get_rand_transaction import get_random_transaction, get_False_positif, get_Frauding
from Matthieu_champ import run_random_forest2, random_forest_predict2, random_forest_predict3
from Cheval_de_course import predict_fraud

import pandas as pd
import joblib
import json

con = Conn()

# Post_training_Model = None
Post_training_Model = joblib.load('mon_champion\modele_rand_forest3.pkl')
# Post_training_Model = joblib.load('mon_champion/model_fraude_ultime.pkl')
model_charge = joblib.load('mon_champion/model_fraude_ultime.pkl')

app = Flask(__name__)
app.secret_key = "super_secret_key_change_this"

@app.after_request
def add_no_cache_headers(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("DATAVIZ.html")


# @app.route("/model")
# @login_required
# def model_page():
#     return render_template("model.html")



@app.route('/')
def index():
    return render_template('index.html')


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()

        cur.execute("SELECT id, password FROM users WHERE email = ?", (email,))
        user = cur.fetchone()
        conn.close()

        if user and check_password_hash(user[1], password):
            session["user_id"] = user[0]
            return redirect(url_for("dashboard"))

        return "Login invalide"

    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    session.clear()
    return redirect(url_for("login"))
    



@app.route("/Sign_Up", methods=["GET", "POST"])
def Sign_Up():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = generate_password_hash(request.form["password"])

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()

        try:
            cur.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                        (username, email, password))
            conn.commit()
        except:
            return "Utilisateur déjà existant"

        conn.close()
        return redirect(url_for("login"))

    return render_template("Sign_Up.html")


@app.route('/DATAVIZ', methods=['GET', 'POST'])
@login_required
def DATAVIZ():
    # On charge le JSON PCA 3D depuis le fichier, pour GET et POST
    with open('data_pca_3d.json', 'r') as f:
        graph_data = json.load(f)
        # graphJSON = json.dumps(graph_data)  # conversion JSON pour Plotly

    if request.method == 'POST':
        # Ici tu peux traiter un formulaire si nécessaire
        # Par exemple, tu peux rediriger après un traitement
        return redirect(url_for('page_accueil'))

    # Pour GET, on rend la page avec le graph
    return render_template('DATAVIZ.html', graph_data=graph_data)



@app.route('/page_accueil', methods=['GET', 'POST'])
@login_required
def page_accueil():

    accuracy = None
    conf_matrix = None
    report = None
    F1_score = None
    Gridscore = None
    global Post_training_Model
    prediction = None
    Faux_positif = None
    Post_training_Model = joblib.load('mon_champion\modele_rand_forest1.pkl')

    conn = con.get_db_connection("fraude_bancaire_id.db")
    Fraude = conn.execute('SELECT * FROM transactions').fetchall()
    conn.close()

    model = None
    if request.method == 'POST':
        model = request.form.get('Model')

        if model == "RandomForest":
            return redirect(url_for('Resultats_RANDOM_FOREST'))
            accuracy, conf_matrix, report, Post_training_Model = run_random_forest2()
            # input_data = get_random_transaction2()
            # prediction = random_forest_predict(Post_training_Model, input_data)
            # print("Prediction for random transaction:", prediction)
            # print("Input data for prediction:", input_data)
            
        if model =="XGboost":
            accuracy, conf_matrix, report, F1_score, Post_training_Model = run_XGBoost()

            # Générer un DataFrame avec des transactions aléatoires
            # input_data = pd.DataFrame()
            # rows = []
            # for i in range(9):
            #     rows.append(get_random_transaction())
            # rows.append(get_random_transaction2())
            # input_data = pd.concat([input_data, pd.DataFrame(rows)], ignore_index=True)
            # print(input_data)

            dfs = []
            # n = int(input("Combien de transactions aléatoires voulez-vous générer ? "))
            m = int(input("Combien de transactions frauduleuses voulez-vous générer ? "))

            # for _ in range(n):
            #     dfs.append(get_random_transaction())
            for _ in range(m):
                dfs.append(get_random_transaction2())

            input_data = pd.concat(dfs, ignore_index=True)
            # input_data = input_data.head(10)


            print("Input data for prediction:", input_data)
            prediction = (f" La résultat dela prédiction est :{XGBoost_predict(Post_training_Model, input_data)}")
            print("Prediction for random transaction:", prediction)
            # Fradage = get_Frauding(prediction, input_data)
            # print(Fradage)
            Faux_positif = get_False_positif(prediction)
            print("False Positifs:", Faux_positif)
            return redirect(url_for('Resultats_RANDOM_FOREST'))
        
        if model =="DATAVIZ":
            # accuracy, conf_matrix, report, F1_score = run_Champion()
            return redirect(url_for('DATAVIZ'))


    return render_template(
        'Page_accueil.html',
        Fraude=Fraude,
        model=model,
        accuracy=accuracy,
        conf_matrix=conf_matrix,
        report=report,
        F1_score=F1_score,
        Gridscore=Gridscore,
        Post_training_Model=Post_training_Model,
        prediction=prediction,
        Faux_positif=Faux_positif,
        # Fradage=Fradage,

    )


@app.route('/New_user')
def New_user():
    return render_template('New_user.html')

@app.route('/Resultats_RANDOM_FOREST', methods=['GET', 'POST'])
@login_required
def Resultats_RANDOM_FOREST():

    global Post_training_Model
    accuracy = None
    conf_matrix = None
    report = None

    if Post_training_Model is None:
        return "❌ Modèle XGBoost non chargé", 500

    dfs = []
    n = int(request.form.get("n", 10))
    m = int(request.form.get("m", 10))
    MAX_FRAUDES = 1613

    if m > MAX_FRAUDES:
        flash(f"Maximum de fraudes disponibles : {MAX_FRAUDES}. Valeur ajustée.")
        m = MAX_FRAUDES

        

    # Transactions normales
    count_normal = 0
    while count_normal < n:
        t = get_random_transaction()
        if not any(df.equals(t) for df in dfs):
            dfs.append(t)
            count_normal += 1

    # Transactions frauduleuses
    count_fraud = 0
    while count_fraud < m < MAX_FRAUDES:
        f = get_random_transaction2()
        if not any(df.equals(f) for df in dfs):
            dfs.append(f)
            count_fraud += 1

    input_data = pd.concat(dfs, ignore_index=True)
    # input_data = pd.DataFrame([input_data])



    # Vérification si le modèle est bien chargé
    print("MODEL =", Post_training_Model)
    # print("TYPE =", type(Post_training_Model))


    prediction= random_forest_predict3(Post_training_Model, input_data)
    input_data = input_data.copy()   # bonne pratique
    input_data["prediction"] = prediction[1]
    Alerte = prediction[0] 

    True_positive = sum((input_data["prediction"] == 1) & (input_data["isFraud"] == 1))
    True_negative = sum((input_data["prediction"] == 0) & (input_data["isFraud"] == 0))
    False_positive = sum((input_data["prediction"] == 1) & (input_data["isFraud"] == 0))
    False_negative = sum((input_data["prediction"] == 0) & (input_data["isFraud"] == 1))

    # Faux_positif = get_False_positif(prediction) # y test manquant ici
    # print("False Positifs:", Faux_positif)

    # Fradage = get_Frauding(prediction, input_data)
    # print(Fradage)

    return render_template(
        "Resultats_RANDOM_FOREST.html",
        input_data=input_data.to_html(index=False),
        Alerte=Alerte,
        # prediction=prediction,
        True_positive=True_positive,
        True_negative=True_negative,
        False_positive=False_positive,
        False_negative=False_negative,
        accuracy=accuracy,
        conf_matrix=conf_matrix,
        report=report,
        m=m,
        n=n,
        # Fradage=Fradage
    )


@app.route('/ultimate')
def ultimate():
    # 1. Charger le dataset de test
    df_test = pd.read_csv('data\dataset_test_prime.csv')
   
    # 2. Prédiction globale
    # La pipeline s'occupe de tout (drop des colonnes, scaling, etc.)
    predictions = model_charge.predict(df_test)
    probabilites = model_charge.predict_proba(df_test)[:, 1]
   
    # Ajouter les résultats au DataFrame
    df_test['Prediction'] = ["FRAUDE" if p == 1 else "SAIN" for p in predictions]
    df_test['Confiance'] = (probabilites * 100).round(2)
    df_test['Realite'] = ["FRAUDE" if r == 1 else "SAIN" for r in df_test['isFraud']]
 
    # 3. Tirage aléatoire équilibré pour la démo
    # On filtre sur la RÉALITÉ pour être sûr de montrer 10 vraies fraudes
    fraudes_reelles = df_test[df_test['isFraud'] == 1]
    sains_reels = df_test[df_test['isFraud'] == 0]
   
    sample_f = fraudes_reelles.sample(n=min(10, len(fraudes_reelles)), random_state=42)
    sample_s = sains_reels.sample(n=min(10, len(sains_reels)), random_state=42)
   
    # Mélange final
    df_final = pd.concat([sample_f, sample_s]).sample(frac=1).reset_index(drop=True)
   
    # Conversion pour Jinja
    transactions = df_final.to_dict(orient='records')
   
    return render_template("ultimate.html", transactions=transactions)



@app.route('/Classification_cheval_de_course', methods=['GET', 'POST'])
def Classification_cheval_de_course():

    model = joblib.load('cheval_de_course\cheval_de_course.pkl')
    scaler = joblib.load('cheval_de_course\scaler_cheval.pkl')
    model_columns = joblib.load('cheval_de_course\columns_cheval.pkl')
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

@app.route('/Analyse_XGboost')
def Analyse_XGboost():


    return render_template('Analyse_XGboost.html')


if __name__ == "__main__":
    app.run(debug=True, port=5001)
        