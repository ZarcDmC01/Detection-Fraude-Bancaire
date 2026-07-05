import random
import sqlite3
import pandas as pd
from sklearn.calibration import LabelEncoder

def get_random_transaction2():
    conn = sqlite3.connect("fraude_bancaire_id2.db")
    cur = conn.cursor()

    # Récupérer l'id d'une fraude au hasard
    cur.execute('SELECT transactionId FROM transactions WHERE isFraud = 1 ORDER BY RANDOM() LIMIT 1')
    random_id = cur.fetchone()[0]
    # m = min(m, max_fraudes)  # On limite à ce qui existe

    # Récupérer toutes les infos pour cette transaction
    cur.execute('SELECT * FROM transactions WHERE transactionId = ?', (random_id,))
    rows = cur.fetchall()
    columns = [desc[0] for desc in cur.description]

    conn.commit()
    conn.close()

    dataframe = pd.DataFrame(rows, columns=columns)
    return dataframe

# un = get_random_transaction()
# print(un)