# TD1 — Introduction au Web Scraping

## Objectifs

- Comprendre ce qu'est le web scraping et à quoi ça sert
- Installer les outils de base (Python, requests, BeautifulSoup)
- Faire sa première requête HTTP
- Parser du HTML et en extraire des données

---

## 1. C'est quoi le web scraping ?

Le **web scraping** consiste à extraire automatiquement des données depuis des pages web.

**Cas d'usage courants :**
- Veille concurrentielle (prix, produits)
- Agrégation de données (actualités, annonces)
- Recherche (données publiques, statistiques)
- Monitoring (disponibilité, changements de contenu)

**Aspects légaux :** Toujours vérifier les conditions d'utilisation du site et le fichier `robots.txt` avant de scraper. Ne pas surcharger un serveur de requêtes.

---

## 2. Installation des outils

### Prérequis

- Python 3.8+
- pip

### Installer les bibliothèques

```bash
pip install requests beautifulsoup4
```

| Bibliothèque      | Rôle                                      |
|--------------------|--------------------------------------------|
| `requests`         | Envoyer des requêtes HTTP (GET, POST...)   |
| `beautifulsoup4`   | Parser et naviguer dans le HTML            |

---

## 3. Faire une requête HTTP

### Comprendre le protocole HTTP

Quand tu tapes une URL dans ton navigateur, il envoie une **requête GET** au serveur. Le serveur répond avec du **HTML** (et un code de statut).

| Code | Signification        |
|------|----------------------|
| 200  | OK — tout va bien    |
| 403  | Accès interdit       |
| 404  | Page non trouvée     |
| 500  | Erreur serveur       |

### Premier script

```python
import requests

# On utilise un site fait exprès pour s'entraîner au scraping
url = "http://books.toscrape.com/"
response = requests.get(url)

print(f"Code de statut : {response.status_code}")
print(f"Longueur du HTML : {len(response.text)} caractères")
print(f"Premiers 500 caractères :\n{response.text[:500]}")
```

**Exercice 3.1 :** Exécute ce script. Quel code de statut obtiens-tu ?

**Exercice 3.2 :** Essaie avec l'URL `http://books.toscrape.com/page-inexistante`. Que se passe-t-il ?

---

## 4. Parser du HTML avec BeautifulSoup

### Le HTML en bref

Le HTML est un langage de **balises** imbriquées :

```html
<html>
  <head><title>Ma Page</title></head>
  <body>
    <h1>Bienvenue</h1>
    <div class="contenu">
      <p>Un paragraphe</p>
      <a href="https://exemple.com">Un lien</a>
    </div>
  </body>
</html>
```

Chaque balise peut avoir :
- Un **nom** (`h1`, `div`, `a`...)
- Des **attributs** (`class`, `href`, `id`...)
- Du **contenu texte**

### Créer un objet BeautifulSoup

```python
from bs4 import BeautifulSoup
import requests

url = "http://books.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

# Récupérer le titre de la page
print(soup.title.text)
```

### Les méthodes essentielles

| Méthode                          | Description                                    |
|----------------------------------|------------------------------------------------|
| `soup.find("balise")`            | Trouve la **première** balise correspondante    |
| `soup.find_all("balise")`        | Trouve **toutes** les balises correspondantes   |
| `soup.find("balise", class_="x")`| Filtre par classe CSS                          |
| `element.text`                   | Récupère le texte contenu dans l'élément       |
| `element["attribut"]`            | Récupère la valeur d'un attribut               |
| `soup.select("selecteur css")`   | Sélection via sélecteur CSS                    |

---

## 5. Exercice guidé — Scraper les livres de books.toscrape.com

Le site [books.toscrape.com](http://books.toscrape.com/) est un site d'entraînement qui liste des livres fictifs.

### Étape 1 : Récupérer la page

```python
import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
```

### Étape 2 : Inspecter la structure

Ouvre le site dans ton navigateur, fais **clic droit > Inspecter** sur un livre. Tu verras que chaque livre est dans une balise `<article class="product_pod">`.

### Étape 3 : Extraire les titres

```python
livres = soup.find_all("article", class_="product_pod")

for livre in livres:
    titre = livre.h3.a["title"]
    print(titre)
```

**Exercice 5.1 :** Combien de livres sont affichés sur la première page ?

### Étape 4 : Extraire les prix

```python
for livre in livres:
    titre = livre.h3.a["title"]
    prix = livre.find("p", class_="price_color").text
    print(f"{titre} — {prix}")
```

**Exercice 5.2 :** Modifie le script pour n'afficher que les livres qui coûtent moins de £30.

### Étape 5 : Extraire les notes (étoiles)

Les notes sont indiquées par une classe CSS sur la balise `<p>` : `star-rating One`, `star-rating Two`, etc.

```python
conversion_notes = {
    "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5
}

for livre in livres:
    titre = livre.h3.a["title"]
    classe_note = livre.find("p", class_="star-rating")["class"]
    # classe_note est une liste, ex: ["star-rating", "Three"]
    note = conversion_notes[classe_note[1]]
    print(f"{titre} — {note}/5")
```

**Exercice 5.3 :** Affiche uniquement les livres avec une note >= 4.

---

## 6. Sauvegarder les données

### En CSV

```python
import csv

with open("livres.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Titre", "Prix", "Note"])

    for livre in livres:
        titre = livre.h3.a["title"]
        prix = livre.find("p", class_="price_color").text
        classe_note = livre.find("p", class_="star-rating")["class"]
        note = conversion_notes[classe_note[1]]
        writer.writerow([titre, prix, note])

print("Données sauvegardées dans livres.csv")
```

### En JSON

```python
import json

donnees = []
for livre in livres:
    donnees.append({
        "titre": livre.h3.a["title"],
        "prix": livre.find("p", class_="price_color").text,
        "note": conversion_notes[livre.find("p", class_="star-rating")["class"][1]]
    })

with open("livres.json", "w", encoding="utf-8") as f:
    json.dump(donnees, f, ensure_ascii=False, indent=2)

print("Données sauvegardées dans livres.json")
```

---

## 7. Bonnes pratiques

1. **Respecter le `robots.txt`** — Vérifie `http://site.com/robots.txt`
2. **Mettre un délai entre les requêtes** — `time.sleep(1)` entre chaque requête
3. **Identifier ton scraper** — Utilise un User-Agent personnalisé :
   ```python
   headers = {"User-Agent": "MonScraper/1.0 (apprentissage)"}
   response = requests.get(url, headers=headers)
   ```
4. **Gérer les erreurs** — Vérifie toujours `response.status_code`
5. **Ne pas surcharger le serveur** — Limite le nombre de requêtes

---

## Résumé

| Concept              | Ce qu'il faut retenir                         |
|----------------------|-----------------------------------------------|
| `requests.get(url)`  | Récupère le HTML d'une page                   |
| `BeautifulSoup`      | Parse le HTML en arbre navigable               |
| `find` / `find_all`  | Cherche des éléments dans l'arbre HTML         |
| `.text`              | Extrait le texte d'un élément                  |
| `["attribut"]`       | Accède aux attributs d'une balise              |
| `csv` / `json`       | Sauvegarde les données extraites               |

**Prochain TD :** Scraping multi-pages et gestion de la pagination.
