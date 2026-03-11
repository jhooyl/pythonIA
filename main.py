from dataLoader import DataLoader
from preProcessing import DataProcessing
from visualization import Visualization
from evaluation import Evaluation
from fileManager import FileManager

from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression

URL = "https://drive.google.com/file/d/1Bz53zyc5ypSbi8W077N74_969PfKp2bt/view?usp=sharing"

def main():

    print("\nChargement...")
    loader = DataLoader(URL)
    
    # Si le chargement a raté, on arrête tout
    if loader.donnees is None:
        print("Erreur : Impossible de charger les donnees")
        return

    loader.afficher_infos()

    print("\nNettoyage et séparation...")
    processor = DataProcessing()
    
    # On nettoie les valeurs manquantes
    df_propre = processor.traiter_valeurs_manquantes(loader.donnees)
    
    y = df_propre['Diabetes_Status']
    X = df_propre.drop(columns=['Diabetes_Status'])
    
    # On crée les jeux d'entraînement et de test
    X_train, X_test, y_train, y_test = processor.separer_train_test(X, y)

    print("\nGeneration des graphiques...")
    print("ATTENTION : Ferme les fenêtres des graphiques pour continuer le programme.")
    
    visu = Visualization(df_propre)
    visu.distribution_age()
    visu.distribution_bmi()
    visu.repartition_diabete()
    visu.relation_age_bmi()
    
    print("Graphiques termines et sauvegardes dans le dossier 'figures'")

    print("\nEntrainement des modeles...")
    
    mes_modeles = {
        "KNN (5 voisins)": KNeighborsClassifier(n_neighbors=5),
        "Arbre de Décision": DecisionTreeClassifier(),
        "Régression Logistique": LogisticRegression(max_iter=1000) 
        # J'ai mis max_iter=1000 pour éviter les erreurs de convergence
    }
    
    # Je les entraîne un par un
    for nom, algo in mes_modeles.items():
        print(f" -> Entrainement de : {nom} ...")
        algo.fit(X_train, y_train)
        
    print("Entrainement termine")


    print("\nests et evaluation...")
    
    evaluateur = Evaluation(X_test, y_test)
    
    evaluateur.tester_et_evaluer(mes_modeles)
    
    evaluateur.afficher_classement()

    print("\nSauvegarde dans un fichier texte...")
    
    # Je construis le texte que je veux garder
    texte_a_sauver = "RÉSULTATS DU PROJET DIABÈTE\n"
    texte_a_sauver += "="*30 + "\n"
    
    # Je récupère les résultats stockés dans l'évaluateur
    for nom, note in evaluateur.resultats:
        texte_a_sauver += f"Modèle : {nom} | Accuracy : {note:.4f}\n"
        
    texte_a_sauver += "="*30 + "\n"
    
    gestionnaire = FileManager("resultats_projet.txt")
    gestionnaire.sauvegarder_resultats(texte_a_sauver)
    
    gestionnaire.relire_resultats()

    print("\n=== FIN DU PROJET ===")

if __name__ == "__main__":
    main()