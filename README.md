<h2>Apprentissage Automatique non Supervisé & NLP</h2>
<h3>Atelier 2 - Mesures de similarité et de dissimilarité</h3>
<h4> Description</h4>
Ce projet s'inscrit dans le cadre du **Master 2 IIBDCC**. Il vise à comprendre et implémenter les concepts mathématiques fondamentaux du Machine Learning liés à la distance et à la ressemblance entre des vectuers de données.<br/>
L'objectif principal est d'analyser le jeu de données **Mall Customers** en utlisant différentes mesures de similarité et de dissimilarité, et comprendre l'impact de la normalisation des données.

<h4> Dataset</h4>
Le projet utilise le fichier "Mall_Customers.csv" situé dans le dossier "datas".
Les variables principales analysées sont :
<ul>
<li>Age</li>
<li>Annuel Income ($) : Revenu annuel (converti de k$ en $ .</li>
<li>Spending Score (1-100) : Score attribué par le magasin en fonction du comportement d'achat.</li>
</ul>

<h4> Etapes Clés</h4>
<ol>
<li>Importation et Exploration des données</li>
<ul>
<li>Etape 1 : Importation des bibliothèques nécessaires</li>
<img src="captures/import-biblio.png">
<br/>
<li>Etape 2 : Chargement du dataset</li>
<img src="captures/chargement_data.png">
<br/>
<li>Etape 3 :  Affichage des premières et dernières lignes</li>
<br/>
<img src="captures/affichage-ligne.png">
<br/>
<img src="captures/5-lignes.png">
<br/>
<img src="captures/5-dernieres-lignes.png">
<br/>
<li>Etape 4 :  Sélection des variables quantitatives</li>
<br/>
Une distance mathématique se calcule sur des nombres.
<ul>
<li>CustomID : est juste un identifiant (pas utile pour le calcul)</li>
<li>Genre : est du texte (Male/Female), on ne peut pas calculer une distance euclidienne directement dessus sans transformation</li>
<li>On garde donc : Age, Annuel Income (k$) et Spending Score (1-100)</li>
</ul>
<br/>
<img src="captures/selection_valeurs_quantitatives.png">
<br/>
<li>Etape 5 :  Changement des valeurs de "Annual Income"</li>
<br/>
<img src="captures/changement-variables.png">
<br/>
<img src="captures/new-5-1-lignes.png">
<br/>
<li>Etape 6 :  Affichage des des 1ères et dernières lignes du dataframe</li>
<br/>
<img src="captures/new-5-1-lignes.png">
<br/>
<img src="captures/new-5-dernieres-lignes.png">
</ul>
<br/>
<li>Mesures de Dissimilarité</li>
<br/>
La <strong>dissimilarité</strong> signifie "à quel point ces deux clients son différents ?". Plus le chiffre est grand, plus ils sont différents. Il permet de quantifier la différence entre deux observations.
<br/>
<br/>
<ul>
<li>Etape 7 : Distance Euclidienne</li>
C'est la distance "à vol d'oiseau" (la ligne droite entre deux points).<br/>
* Formule : <br/>
              /---------------------------------<br/>
            \/(x2 - x1)**2 + (y2 - y1)**2 + ...
<br/>
<br/>
<img src="captures/dist_euclidienne.png">
<br/>
* Affichage de la distance entre les 5 premiers clients
<br/>
<img src="captures/dist_euc_5.png">
<br/>
<img src="captures/matrice_euclidienne.png">
<br/>
<img src="captures/Diatnce_Euclidienne_10_Clients.png">
<br/>
<br/>
<li>Etape 8 : Distance de Manhattan</li>
<br/>
C'est la distance "taxi" (On se déplace uniquement à l'horizontale et à la verticale).<br/>
<strong>Formule : |x2 - x1| + |y2 - y1| + ...</strong>
<br/>
<br/>
<img src="captures/dist_manhattan.png">
<br/>
<br/>
<img src="captures/matrice_manhattan.png">
<br/>
<br/>
<img src="captures/Diastance_Manhattan_10_Clients.png">
<br/>
<br/>
<li>Etape 9 : Normalisation des données</li>
<br/>
<br/>
<img src="captures/donnes-normalisees.png">
<br/>
<br/>
<img src="captures/result-donnees-normalisees.png">
<br/>
<br/>
<li>Etape 10 : Recalculons les distances et concluons</li>
</ul>
</ol>