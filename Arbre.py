from decisionTree.Noeud import Noeud  

class Arbre:
    def __init__(self, max_depth, min_sample_leaf, noeud_parent):
        self.max_depth = max_depth
        self.min_sample_leaf = min_sample_leaf
        self.noeud_parent = noeud_parent

def fit(self, X, y):
    self.noeud_parent.split(X, y, self.max_depth)

def afficher_arbre(self):
    self.noeud_parent.afficher_noeud()