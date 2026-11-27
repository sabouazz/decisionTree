from Noeud import Noeud  
from Arbre import Arbre  
from Test import Test 


###################### Imports utiles ########################

#generiques
import numpy as np
import pandas as pd

import datetime




#standardisation, entrainement, k-cross validation
from sklearn.model_selection import train_test_split

from sklearn.model_selection import GridSearchCV
from sklearn.model_selection import RandomizedSearchCV
from sklearn.linear_model import Ridge
from sklearn.model_selection import (
    StratifiedKFold,
    cross_val_score,
    cross_validate,
    cross_val_predict
)


#Classifiers
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier


#métriques
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    average_precision_score
)


######################## Main ##########################


#df = pd.read_csv('traction.csv', sep = ";")
df = pd.read_csv('traction.csv', sep = ";")
df_test = pd.read_csv('traction_test.csv', sep = ";")
X_test = df_test.drop(columns=['traction'])
y_test = df_test['traction']
X = df.drop(columns=['traction'])
y = df['traction']
#X_train, X_test, y_train, y_test = train_test_split(X, y, random_state = 42, 
#                                                    test_size = 0.3, stratify=y)

print(X)
print(y)
max_depth = 5
min_sample_leaf = 3

mon_arbre = Arbre(max_depth, min_sample_leaf) 
mon_arbre.fit(X, y) 
mon_arbre.afficher_arbre()
y_pred = mon_arbre.predict(X_test)
print(y_pred)

print("Accuracy :", accuracy_score(y_test, y_pred))
print("Balanced accuracy :", balanced_accuracy_score(y_test, y_pred))
print("Precision :", precision_score(y_test, y_pred))
print("Recall :", recall_score(y_test, y_pred))
print("F1-score :", f1_score(y_test, y_pred))
