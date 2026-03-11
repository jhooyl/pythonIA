import matplotlib.pyplot as plt
import os

class Visualization:
    def __init__(self, df):
        self.df = df
        
        if not os.path.exists("figures"):
            os.makedirs("figures")
            print("Dossier 'figures' cree")

    def distribution_age(self):
        print("Creation du graphique de l'age...")
        
        plt.figure(figsize=(8, 6))
        
        # Histogramme simple de la colonne age
        self.df['Age'].hist(bins=13, color='skyblue', edgecolor='black')
        
        plt.title("Distribution de l'age")
        plt.xlabel("Groupe d'age (1 = Jeune, 13 = age)")
        plt.ylabel("Nombre de personnes")
        

        plt.savefig("figures/distribution_age.png")
        plt.show()
        plt.close()

    def distribution_bmi(self):
        print("graphique de l'IMC")
        
        plt.figure(figsize=(8, 6))
        

        self.df['BMI'].hist(bins=50, color='lightgreen', range=(15, 55), edgecolor='black')
        
        plt.title("Distribution de l'IMC")
        plt.xlabel("IMC")
        plt.ylabel("Nombre de personnes")
        
        plt.savefig("figures/distribution_bmi.png")
        plt.show()
        plt.close()

    def repartition_diabete(self):
        print("graphique Diabetique vs Non-Diabetique...")
        
        plt.figure(figsize=(6, 6))
        
        # On compte combien il y a de 0 et de 1
        comptes = self.df['Diabetes_Status'].value_counts()
        
        comptes.plot(kind='pie', autopct='%1.1f%%', labels=['Non Diabétique', 'Diabétique'], colors=['lightblue', 'salmon'])
        
        plt.title("Répartition des patients")
        plt.ylabel("") 
        
        plt.savefig("figures/repartition_diabete.png")
        plt.show()
        plt.close()

    def relation_age_bmi(self):
        print("Creation du graphique relation age / IMC...")
        
        plt.figure(figsize=(10, 6))

        # alpha=0.1 rend les point transparent car il y a huge data
        plt.scatter(self.df['Age'], self.df['BMI'], alpha=0.05, color='purple')
        
        plt.title("Relation entre l'age et l'IMC")
        plt.xlabel("Groupe d'age")
        plt.ylabel("IMC")
        
        plt.savefig("figures/relation_age_bmi.png")
        plt.show()
        plt.close()