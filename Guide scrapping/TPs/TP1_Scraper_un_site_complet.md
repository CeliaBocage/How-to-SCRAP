# TP1 — Scraper un site complet

## Objectif

Mettre en pratique les notions du TD1 en construisant un scraper complet qui :
1. Parcourt **toutes les pages** de books.toscrape.com
2. Extrait les infos de **chaque livre**
3. Sauvegarde le tout dans un **fichier CSV**

**Site cible :** [http://books.toscrape.com/](http://books.toscrape.com/)

**Durée estimée :** 1h - 1h30

---

## Consignes

### Partie 1 — Scraper une seule page (rappel)

Écris un script `scraper.py` qui :

- Récupère la page d'accueil de books.toscrape.com
- Pour chaque livre de la page, extrait :
  - Le titre
  - Le prix (en float, sans le symbole `£`)
  - La note (en entier de 1 à 5)
- Affiche les résultats dans le terminal

**Indice :** Pour convertir le prix en float :
```python
prix_texte = "£23.45"
prix_float = float(prix_texte[1:])  # retire le £ et convertit
"""ERROR : C'est 2: ici car il y a un espace avant le pound"""
```

---

### Partie 2 — Gérer la pagination

Le site a **50 pages** de livres. Les URLs suivent ce schéma :
- Page 1 : `http://books.toscrape.com/catalogue/page-1.html`
- Page 2 : `http://books.toscrape.com/catalogue/page-2.html`
- ...
- Page 50 : `http://books.toscrape.com/catalogue/page-50.html`

Modifie ton script pour :

1. Boucler sur toutes les pages (de 1 à 50)
2. Extraire les livres de chaque page
3. Ajouter un `time.sleep(0.5)` entre chaque requête
4. Afficher la progression (ex: `Page 3/50 — 60 livres récupérés`)

**Indice :**
```python
import time

for num_page in range(1, 51):
    url = f"http://books.toscrape.com/catalogue/page-{num_page}.html"
    # ... ta logique ici ...
    time.sleep(0.5)
```

---

### Partie 3 — Sauvegarder en CSV

Sauvegarde tous les livres dans un fichier `resultats.csv` avec les colonnes :

| Titre | Prix | Note |
|-------|------|------|

Le fichier doit :
- Être encodé en UTF-8
- Contenir une ligne d'en-tête
- Contenir une ligne par livre

---

### Partie 4 — Aller plus loin (bonus)

#### 4.1 — Accéder à la page de détail de chaque livre

Chaque livre a une page de détail avec plus d'infos. Le lien est dans l'attribut `href` de la balise `<a>` du titre.

Modifie ton script pour :
1. Récupérer l'URL de la page de détail de chaque livre
2. Visiter cette page
3. Extraire en plus :
   - La **description** du livre
   - La **catégorie**
   - Le **nombre en stock** (ex: "In stock (22 available)")

**Indice pour construire l'URL complète :**
```python
lien_relatif = livre.h3.a["href"]
url_detail = f"http://books.toscrape.com/catalogue/{lien_relatif}"
```

**Indice pour le stock :**
```python
import re

texte_stock = "In stock (22 available)"
nombre = int(re.search(r"\d+", texte_stock).group())
```

#### 4.2 — Filtrage et statistiques

À partir de ton CSV final, écris un petit script `analyse.py` qui affiche :

- Le nombre total de livres
- Le prix moyen
- Le livre le plus cher et le moins cher
- La répartition par note (combien de livres à 1 étoile, 2 étoiles, etc.)
- Les 5 catégories avec le plus de livres (si tu as fait le 4.1)

---

## Structure attendue des fichiers

```
TPs/
├── TP1_Scraper_un_site_complet.md   (cet énoncé)
├── scraper.py                        (ton script principal)
├── analyse.py                        (bonus — script d'analyse)
└── resultats.csv                     (fichier généré)
```

---

## Critères de validation

| Critère                                         | Points |
|--------------------------------------------------|--------|
| Le script récupère les livres d'une page         | /4     |
| La pagination fonctionne (50 pages)              | /4     |
| Un délai est respecté entre les requêtes         | /2     |
| Les données sont sauvées en CSV correct          | /4     |
| Le code est lisible et commenté                  | /2     |
| Gestion des erreurs (try/except, status_code)    | /2     |
| **Bonus** : page de détail                       | /2     |
| **Bonus** : script d'analyse                     | /2     |
| **Total**                                        | **/20**|

---

## Rappels utiles

```python
import requests
from bs4 import BeautifulSoup
import csv
import time

# Requête avec User-Agent
headers = {"User-Agent": "MonScraper/1.0 (apprentissage)"}
response = requests.get(url, headers=headers)

# Vérifier le statut
if response.status_code != 200:
    print(f"Erreur {response.status_code} pour {url}")

# Parser
soup = BeautifulSoup(response.text, "html.parser")

# Trouver des éléments
elements = soup.find_all("article", class_="product_pod")

# Écrire en CSV
with open("resultats.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Titre", "Prix", "Note"])
    writer.writerow(["Un livre", 23.45, 4])
```

Bon courage !
