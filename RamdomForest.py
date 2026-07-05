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

# def run_random_forest():

# 1. Chargement et Préparation des Données
# Remplacer 'transactions.csv' par le nom de ton fichier
df = pd.read_csv('transaction.csv') 

# Encodage du type de transaction (PAYMENT, TRANSFER, etc.) en nombres
#=========================================================================
# Pour mettre les valeur catégoriciel en label
# le = LabelEncoder()
# df['type'] = le.fit_transform(df['type'])

#=========================================================================

# Sélection des features (X) basées sur ton MLD final
# On exclut les IDs et les noms de comptes qui ne sont pas prédictifs


#===================================================================================================
# ça c'est les feathures en x et la target en y

features = ['type', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 'oldbalanceDest', 'newbalanceDest']
X = df[features]
y = df['isFraud']
#===================================================================================================

# 2. Séparation des données (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Normalisation (Important pour les montants élevés)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 4. Entraînement du Modèle Random Forest
model = RandomForestClassifier(n_estimators=100, random_state=42)
x_train_smoth, y_train_smoth = SMOTHy(X_train, y_train)
model.fit(x_train_smoth, y_train_smoth) #model.fit(X_train, y_train)

# 5. Évaluation
y_pred = model.predict(X_test)

#6. GridSearch

# GridS(x_train_smoth, y_train_smoth, X_test , y_test)


print("==========Resultat RamdomForest==========")
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))
    # return accuracy, conf_matrix, report
