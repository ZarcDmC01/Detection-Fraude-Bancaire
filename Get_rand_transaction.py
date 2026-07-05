import random
import sqlite3
import pandas as pd
from sklearn.calibration import LabelEncoder

def get_random_transaction():
    conn = sqlite3.connect("fraude_bancaire_id2.db")
    cur = conn.cursor()

    # Récupérer l'id d'une fraude au hasard
    cur.execute('SELECT transactionId FROM transactions WHERE isFraud = 0 ORDER BY RANDOM() LIMIT 1')
    random_id = cur.fetchone()[0]

    # Récupérer toutes les infos pour cette transaction
    cur.execute('SELECT * FROM transactions WHERE transactionId = ?', (random_id,))
    rows = cur.fetchall()
    columns = [desc[0] for desc in cur.description]

    conn.commit()
    conn.close()

    dataframe = pd.DataFrame(rows, columns=columns)
    return dataframe

def get_False_positif(prediction):
    if prediction == 1: # y test manquant ici
        conn = sqlite3.connect("fraude_bancaire_id.db")
        cur = conn.cursor()
        get_False_positif = cur.execute('SELECT * FROM transactions').fetchall()

        conn.commit()
        conn.close()

        return get_False_positif
    
def get_Frauding(prediction, df):
    """
    Renvoie toutes les lignes de df où la prédiction vaut 1 (fraude détectée).
    
    prediction : array/list de 0/1
    df : DataFrame original utilisé pour la prédiction
    """
    df_copy = df.copy()
    df_copy['prediction'] = prediction  # ajoute les prédictions au DataFrame
    # Sélection des lignes où prediction == 1
    fp_df = df_copy[df_copy['prediction'] == 1]
    return fp_df


# un = get_random_transaction()
# print(un)