from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

class ModelTester:
    def __init__(self, X_train, y_train, X_test, y_test):

        self.X_train = X_train
        self.y_train = y_train
        self.X_test = X_test
        self.y_test = y_test

    def tester_algorithmes(self):
        print("\nDemarrage du comparatif des modeles")
        
        modeles = {
            "Arbre de decision": DecisionTreeClassifier(),

            "Regression logistique": LogisticRegression(max_iter=1000),

            "KNN (5 voisins)": KNeighborsClassifier(n_neighbors=5),

            # ca prend bcp de temps donc jai enlve : "SVM (Support Vector Machine)": SVC() ?
        }

        for nom, algo in modeles.items():
            print(f"Modele en cours : {nom} ...")
            
            algo.fit(self.X_train, self.y_train)
            print(" Entrainement termine")
            
            predictions = algo.predict(self.X_test)
            

            score = accuracy_score(self.y_test, predictions)
            print(f"Precision obtenue : {score * 100:.2f} %")

        print("Tous les tests sont finis")