class FileManager:
    def __init__(self, nom_fichier):
        self.nom_fichier = nom_fichier

    def sauvegarder_resultats(self, texte_a_sauvegarder):
        print(f"Enregistrement dans le fichier '{self.nom_fichier}'...")
        
        with open(self.nom_fichier, "w", encoding="utf-8") as f:
            f.write(texte_a_sauvegarder)
            
        print("Sauvegarde terminee")

    def relire_resultats(self):
        print(f"\nLecture du contenu de '{self.nom_fichier}' :")
        print("-" * 30)
        
        try:
            with open(self.nom_fichier, "r", encoding="utf-8") as f:
                contenu = f.read()
                print(contenu)
        except:
            print("Erreur : Le fichier n'existe pas encore")
            
        print("-" * 30)