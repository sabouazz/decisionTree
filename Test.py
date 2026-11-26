

class Test:
    def __init__(self, nom_colonne, signe, seuil):
        self.nom_colonne = nom_colonne
        self.signe = signe
        self.seuil= seuil

def faire_le_test(self, df):
    for el in df[self.nom_colonne]:
