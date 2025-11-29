#--------------------------------------------#
#--- IMPORT DES BIBLIOTHEQUES NECESSAIRES ---#
#--------------------------------------------#

import pandas as pnd
import numpy as np
from sklearn.metrics.pairwise import euclidean_distances, manhattan_distances, cosine_similarity
from sklearn.preprocessing import MinMaxScaler
import seaborn as sns
import matplotlib.pyplot as plt

#--------------------------------------------#
#------------ CHARGEMENT DU DATATSET --------#
#--------------------------------------------#

df = pnd.read_csv('datas/Mall_Customers.csv')

#-------------------------------------------------------------------------#
#------------ AFFICHAGE DES 1ERE ET DERNIERES LIGNES DU DATAFRAME --------#
#-------------------------------------------------------------------------#

 # Affiche les 5 premières lignes
print("------ Les 5 premières lignes ------")
print(df.head())

 # Affiche les 5 dernières lignes
print("------ Les 5 dernières lignes ------")
print(df.tail())

#-------------------------------------------------------------------------#
#------------------- SELECTION DES VARIABLES QUANTITATIVES ---------------#
#-------------------------------------------------------------------------#

data = df[['Age', 'Annual Income (k$)', 'Spending Score (1-100)']]
print(data.head())

#-------------------------------------------------------------------------#
#------------------- CHANGEMENT DES VALEURS DE "ANNUAL INCOME" ------------#
#-------------------------------------------------------------------------#

 # On multiplie la colonne par 1000
data['Annual Income (k$)'] = data['Annual Income (k$)']*1000

 # On renomme la colonne
data = data.rename(columns={'Annual Income (k$)':'Annual Income ($)'})

print("--------------- Les 5 premières lignes ------------------------")
print(data.head())

print("---------------- Les 5 dernières lignes -----------------------")
print(data.tail())

#-------------------------------------------------------------------------#
#------------------- MESURES DE DISSIMILARITE ---------------------------#
#-------------------------------------------------------------------------#
print("---------------- Distance entre les 5 premiers clients -----------------------")
dist_euc = euclidean_distances(data)

print(f"Matrice euclidienne (5x5) : \n {dist_euc[:5, :5]}")

# print("------------- Distance entre le client 1  et 3 ------------------------------")
# print(dist_euc[0, 2].round(2))

# # Visualisation avec une heatmap (carte de chaleur)
# plt.figure(figsize=(12,10))
#
# sns.heatmap(dist_euc[:10, :10], annot=True, fmt='.0f', cmap='Reds')
# plt.title("Distance Euclidienne (10 premiers clients) \n Données non normalisées")
# plt.xlabel("ID Client (index)")
# plt.ylabel("ID Client (index)")
# plt.show()

print("---------------- Distance Manhattan entre les 10 premiers clients -----------------------")
dist_man = manhattan_distances(data)
print(f"\n {dist_man[:10, :10]}")

# Visualisation avec une heatmap (carte de chaleur)
# plt.figure(figsize=(12,10))
#
# sns.heatmap(dist_man[:10, :10], annot=True, fmt='.0f', cmap='Blues')
# plt.title("Distance Manhattan (10 premiers clients) \n Données non normalisées")
# plt.xlabel("ID Client (index)")
# plt.ylabel("ID Client (index)")
# plt.show()

# Normalisation des données
scaler = MinMaxScaler()

# fit_transform() calcul le min/max et transforme les données
data_scaled = scaler.fit_transform(data)

data_n = pnd.DataFrame(data_scaled, columns=data.columns)
print(f"Données normalisées : \n{data_n[:10]}")
