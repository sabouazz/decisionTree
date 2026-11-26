class Test:
    def __init__(self, nom_colonne, signe, seuil):
        self.nom_colonne = nom_colonne
        #self.signe = signe --> on fait toujours le signe inférieur
        self.seuil= seuil

def faire_le_test(self, X,y, signe):
    df = X
    df['traction'] = y 
    for el in df[self.nom_colonne]:
        if signe:
            df_true = df[df[self.nom_colonne] >= self.seuil]
            df_false = df[df[self.nom_colonne] < self.seuil]
        else:
            df_true = df[df[self.nom_colonne] < self.seuil]
            df_false = df[df[self.nom_colonne] >= self.seuil]
        

    proportion_Enfant_1 = df_true['traction'].sum()/len(df_true['traction'])
    proportion_Enfant_2 =df_false['traction'].sum()/len(df_false['traction'])
    return proportion_Enfant_1, proportion_Enfant_2
        
    

def afficher_test(self):
    print("test:", self.nom_colonne, "<", self.seuil)
