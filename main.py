from decisionTree.Noeud import Noeud  
from decisionTree.Arbre import Arbre  
from decisionTree.Test import Test 
from utilitaires import best_split

###################### Imports utiles ########################

#generiques
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import rcParams
%matplotlib inline
import datetime

#plots
from sklearn.tree import plot_tree

#linear regression
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
#dummy
from sklearn.dummy import DummyRegressor
from sklearn.dummy import DummyClassifier

#pre-traitements
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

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

import xgboost as xgb

#Clusters
from sklearn.cluster import KMeans, SpectralClustering, AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from scipy.cluster.hierarchy import dendrogram, linkage

#métriques
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    average_precision_score
)

from sklearn.metrics import silhouette_score


######################## Main ##########################


df = pd.read_csv('traction.csv', sep = ";")
X = df.drop(columns=['traction'])
y = df['traction']
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state = 42, 
                                                    test_size = 0.3, stratify=y)

max_depth = 5
min_sample_leaf = 3
noeud_parent = Noeud(0, NULL, NULL, NULL)
mon_arbre = Arbre(max_depth, min_sample_leaf, noeud_parent) 
mon_arbre.fit(X_train, y_train) 