class Test:
    def __init__(self, nom_colonne, signe, seuil):
        self.nom_colonne = nom_colonne
        self.signe = signe
        self.seuil= seuil
    
    def faire_le_test(self, X):
        mask = (X[self.nom_colonne] < self.seuil) != self.signe
        gidx = X[mask].index
        didx = X[~mask].index
        return gidx, didx
            
    def afficher_test(self):
        print("test:", self.nom_colonne, "<", self.seuil)
