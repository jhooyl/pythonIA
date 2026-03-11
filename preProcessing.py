from sklearn.model_selection import train_test_split

class DataProcessing:
    def __init__(self):
        pass

    def traiter_valeurs_manquantes(self, df):
        # is there holes?
        nombre_vide = df.isnull().sum().sum()
        
        print("Nombre de val vides:", nombre_vide)
        
        if nombre_vide > 0:
            print(" supprime les lignes vide ou incomplete")
            df = df.dropna()
            print("nettoyage termine")
        else:
            print("rien a nettoyer")
            
        return df

    def separer_train_test(self, X, y):
        print("data en 80% train et 20% test...")

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        print("Taille entrainement :", X_train.shape)
        print("Taille test        :", X_test.shape)
        
        return X_train, X_test, y_train, y_test 