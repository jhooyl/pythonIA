import pandas as pd
import gdown
import os

class DataLoader:
    def __init__(self, url):
        self.url = url
        self.donnees = None
        self.nom_fichier_local = "diabetes_data.csv"
        self.charger_donnees()

    def charger_donnees(self):
        print(f"Telechargement des donnees avec gdown ---")
        
        if not os.path.exists(self.nom_fichier_local):
            try:

                gdown.download(self.url, self.nom_fichier_local, quiet=False, fuzzy=True)
                print("✅ Telechargement termine")
            except Exception as e:
                print(f"Erreur gdown : {e}")
                return
        else:
            print("pas besoin retelecharger")

        print("Lecture du fichier CSV...")
        try:
            self.donnees = pd.read_csv(self.nom_fichier_local)
            print("data charged dan panda")
        except Exception as e:
            print(f"Erreur Pandas : {e}")

    def afficher_infos(self):
        if self.donnees is not None:
            print(f"Dimensions : {self.donnees.shape[0]} lignes x {self.donnees.shape[1]} colonnes")
        else:
            print("Aucune data charge")

    def separer_features_target(self):
        if self.donnees is not None:
            if 'Diabetes_binary' in self.donnees.columns:
                y = self.donnees['Diabetes_Status']
                X = self.donnees.drop(columns=['Diabetes_Status'])
                return X, y
            else:
                print("Erreur : Colonne 'Diabetes_Status' introuvable.")
        return None, None