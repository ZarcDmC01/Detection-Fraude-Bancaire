from imblearn.over_sampling import SMOTE

def SMOTHy(x_train, y_train):
    seed = 5
    smote = SMOTE(sampling_strategy='auto', random_state=seed, k_neighbors=7)
    x_train_smote, y_train_smote = smote.fit_resample(x_train, y_train)
    return x_train_smote, y_train_smote
