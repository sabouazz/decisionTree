from Test import Test 
import random
import pandas as pd
class Noeud:
    def __init__(self, valeur_proportion, enfant_1, enfant_2, test):
        self.valeur_proportion = valeur_proportion
        self.enfant_1 = enfant_1
        self.enfant_2 = enfant_2
        self.test = test

    def split(self, X, y, max_depth):
        #test d'arrêt
        if self.valeur_proportion == round(self.valeur_proportion):
            return
        if max_depth == 0:
            return

        #feature = random.choice(X.columns)
        feature = self.find_best_feature(X,y)
        signe, seuil, indexeG, indexeD = self.best_split(X, y, feature)

        self.test = Test(feature, signe, seuil)

        X_gauche, X_droit, y_gauche, y_droit = self.split_data(X, y, indexeG, indexeD)

        prop_g = y_gauche.sum()/len(y_gauche)
        prop_d = y_droit.sum()/len(y_droit)

        self.enfant_1 = Noeud(prop_g, None, None, None)
        self.enfant_1.split(X_gauche, y_gauche, max_depth-1)

        self.enfant_2 = Noeud(prop_d, None, None, None)
        self.enfant_2.split(X_droit, y_droit, max_depth-1)

        return

    def split_data(self, X, y, gidx, didx):
        X_gauche = X.loc[gidx]
        X_droit = X.loc[didx]
        y_gauche = y.loc[gidx]
        y_droit = y.loc[didx]

        return X_gauche, X_droit, y_gauche, y_droit

    def best_split(self, X, y, feature, balance_factor=0.5):
        x = X[feature]

        # One row per distinct feature value (sorted), with sample counts
        g = y.groupby(x).agg(['sum', 'count']).sort_index()
        df = pd.DataFrame(index=g.index)
        df['n1'] = g['sum']                 # number of 1s in group
        df['n0'] = g['count'] - g['sum']    # number of 0s in group
        df['n'] = g['count']

        df['cumsum0_L'] = df['n0'].cumsum()
        df['cumsum1_R'] = df['n1'][::-1].cumsum()

        df['cumsum0_R'] = df['n1'].cumsum()
        df['cumsum1_L'] = df['n0'][::-1].cumsum()

        df['seq'] = df['n'].cumsum()              # samples on the left (inclusive)
        df['seq_rev'] = df['n'][::-1].cumsum()    # samples from here to the end

        df['L0'] = df['cumsum0_L'] * df['seq'].pow(balance_factor - 1.0)
        df['R1'] = df['cumsum1_R'] * df['seq_rev'].pow(balance_factor - 1.0)

        df['L1'] = df['cumsum0_R'] * df['seq'].pow(balance_factor - 1.0)
        df['R0'] = df['cumsum1_L'] * df['seq_rev'].pow(balance_factor - 1.0)

        df['pure-01'] = df['L0'] + df['R1'].shift(-1, fill_value=0)
        df['pure-10'] = df['L1'] + df['R0'].shift(-1, fill_value=0)

        df['pure'] = df[['pure-01', 'pure-10']].max(axis=1)
        df['sign'] = df['pure-01'] > df['pure-10']

        pos = df['pure'].to_numpy().argmax()
        threshold = df.index[pos]
        sign = df['sign'].iloc[pos]

        # Map back to the original rows
        mask = x <= threshold
        left_idx = X.index[mask]
        right_idx = X.index[~mask]

        return sign, threshold, left_idx, right_idx

    def afficher_noeud(self, depth):
        print(' ' * depth, self.valeur_proportion, f"{self.test.nom_colonne} {'>' if self.test.signe else '<'} {self.test.seuil}" if self.test else '')
        if self.test is None:
            return
        self.enfant_1.afficher_noeud(depth+1)
        self.enfant_2.afficher_noeud(depth+1)

    def predict(self, X, idx_noeud, y_to_fill):
        if self.test is None:
            y_to_fill.loc[idx_noeud] = round(self.valeur_proportion)
            return

        X = X.loc[idx_noeud]
        gidx, didx = self.test.faire_le_test(X)
        self.enfant_1.predict(X, gidx, y_to_fill)
        self.enfant_2.predict(X, didx, y_to_fill)

    def find_best_feature(self,X, y):
        best_score = 0
        best_feature = X.columns[0]
        print("cherche feature: ")
        for col in X.columns:
            X = X.sort_values(col)
            y.reindex(X.index)
            
            I=pd.Series(y.reset_index(drop=True)[lambda x: x == 1].index).mean() + 0.5
            M=len(y)/2
            A=len(y)-sum(y)/2
            score=abs(I-M)/abs(A-M)
            print(f" {col}: A={A}, M={M}, I={I}, N={len(y)} -- score: {score}")
            if score > best_score:
                best_score = score
                best_feature = col

        print(f"best: {best_feature}")
        return best_feature
            

        
        

