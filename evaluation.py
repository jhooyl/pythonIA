from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

class Evaluation:
    def __init__(self, X_test, y_test):
        self.X_test = X_test
        self.y_test = y_test
        self.resultats = []

    def tester_et_evaluer(self, modeles):

        print("Debut de l'evaluation")

        for nom, modele in modeles.items():
            print(f"\nTest du modele : {nom}")
            
            predictions = modele.predict(self.X_test)
            
            accuracy = accuracy_score(self.y_test, predictions)
            matrice = confusion_matrix(self.y_test, predictions)
            rapport = classification_report(self.y_test, predictions)
            
            print(f"Accuracy (Taux de reussite) : {accuracy}")
            print("Matrice de confusion :")
            print(matrice)
            print("Rapport de classification :")
            print(rapport)
            
            self.resultats.append((nom, accuracy))

    def afficher_classement(self):
        print("CLASSEMENT DES MODÈLES")
        
        self.resultats.sort(key=lambda x: x[1], reverse=True)
        

        for nom, score in self.resultats:
            print(f"{nom} : {score:.4f}")