from Noeud import Noeud  
import pandas as pd
class Arbre:
    def __init__(self, max_depth, min_sample_leaf):
        self.max_depth = max_depth
        self.min_sample_leaf = min_sample_leaf
        self.noeud_parent = Noeud(0.5, None, None, None)

    def fit(self, X, y):
        prop = y.sum()/len(y)
        self.noeud_parent.valeur_proportion = prop
        self.noeud_parent.split(X, y, self.max_depth)

    def predict(self, X):
        y = pd.Series(index=X.index, name='y')
        self.noeud_parent.predict(X, X.index, y)
        return y

    def afficher_arbre(self):
        self.noeud_parent.afficher_noeud(0)