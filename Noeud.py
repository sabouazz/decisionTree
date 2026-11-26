from decisionTree.Test import Test 
import random
from utilitaires import best_split
class Noeud:
    def __init__(self, valeur_proportion, enfant_1, enfant_2, test):
        self.valeur_proportion = valeur_proportion
        self.enfant_1 = enfant_1
        self.enfant_2 = enfant_2
        self.test = test

def split(self, X, y, max_depth):
    profondeur = 0
    #test d'arrêt
    if self.valeur_proportion == round(self.valeur_proportion):
        return
    if profondeur == max_depth:
        return

    feature = random.choice(X.columns)
    signe, seuil, indexeG, indexeD = best_split(X, y, feature)

    mon_test = Test(feature, seuil)
    proportion_Enfant_1, proportion_Enfant_2 = mon_test.faire_le_test(X,y, signe)
    #Mise à jour des enfants
    self.enfant_1.valeur_proportion = proportion_Enfant_1
    self.enfant_2.valeur_proportion = proportion_Enfant_2
    self.enfant_1.split()
    self.enfant_2.split()

def afficher_noeud(self):
    print(self.valeur_proportion)
    self.enfant_1.afficher_noeud()
    self.enfant_1.afficher_noeud()
    self.test.afficher_test()

