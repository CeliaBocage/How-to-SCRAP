from bs4 import BeautifulSoup
import requests

# EXERCICE 3.1 =======================================

print("\n============== EXERCICE 3.1 =====================\n")

# On utilise un site fait exprès pour s'entraîner au scraping
url1 = "http://books.toscrape.com/"
response1 = requests.get(url1)

print(f"Code de statut : {response1.status_code}\n")
print(f"Longueur du HTML : {len(response1.text)} caractères\n")
print(f"Premiers 500 caractères :\n{response1.text[:500]} \n")

"""
Reponse : 

Code de statut : 200
Longueur du HTML : 51294 caractères
Premiers 500 caractères :
<!DOCTYPE html>
<!--[if lt IE 7]>      <html lang="en-us" class="no-js lt-ie9 lt-ie8 lt-ie7"> <![endif]-->
<!--[if IE 7]>         <html lang="en-us" class="no-js lt-ie9 lt-ie8"> <![endif]-->
<!--[if IE 8]>         <html lang="en-us" class="no-js lt-ie9"> <![endif]-->
<!--[if gt IE 8]><!--> <html lang="en-us" class="no-js"> <!--<![endif]-->
    <head>
        <title>
    All products | Books to Scrape - Sandbox
</title>

        <meta http-equiv="content-type" content="text/html; charset=UTF-8" /
"""

# CODE STATUT : 200

# EXERCICE 3.2 =======================================

#print("\n============== EXERCICE 3.2 =====================\n")

#url2 = "`http://books.toscrape.com/page-inexistante`"
#response2 = requests.get(url2)

#print(f"Code de statut : {response2.status_code}")

#Il y a une BIG erreur

print("----- Section 4 ----- \n")

soup = BeautifulSoup(response1.text, "html.parser")

# Récupérer le titre de la page
print(soup.title.text)

# EXERCICE 5 =======================================

print("\n============== EXERCICE 5 =====================\n")

print("etape 1 deja faite\n etape 2 faite en ligne\n etape 3 : \n")

livres = soup.find_all("article", class_="product_pod")

count = 0
for livre in livres:
    titre = livre.h3.a["title"]
    print(titre + "\n")
    count += 1

"""
Beaucoup de nom de livre s'affichent : 

A Light in the Attic

Tipping the Velvet

Soumission

Sharp Objects

Sapiens: A Brief History of Humankind

The Requiem Red

The Dirty Little Secrets of Getting Your Dream Job

The Coming Woman: A Novel Based on the Life of the Infamous Feminist, Victoria Woodhull

The Boys in the Boat: Nine Americans and Their Epic Quest for Gold at the 1936 Berlin Olympics

The Black Maria

Starving Hearts (Triangular Trade Trilogy, #1)

Shakespeare's Sonnets

Set Me Free

Scott Pilgrim's Precious Little Life (Scott Pilgrim #1)

Rip it Up and Start Again

Our Band Could Be Your Life: Scenes from the American Indie Underground, 1981-1991

Olio

Mesaerion: The Best Science Fiction Stories 1800-1849

Libertarianism for Beginners

It's Only the Himalayas
"""

# Exercie 5.1 =======================================================

print("\n============== EXERCICE 5.1 =====================\n")

print(count)

"""
20 livres sont affiches sur la premiere page
"""

print("\n etape 4 :\n")
for livre in livres:
    titre = livre.h3.a["title"]
    prix = livre.find("p", class_="price_color").text
    print(f"{titre} — {prix} \n")


# Exercie 5.2 =======================================================

print("\n============== EXERCICE 5.2 =====================\n")

for livre in livres :
    titre = livre.h3.a["title"]
    prix = livre.find("p", class_="price_color").text
    prixtraite = prix.split("£")
    pr = float(prixtraite[1])
    if pr < 30 :
        print(f"{titre} - {prix} \n")

        """
        The Requiem Red + Â£22.65 

The Coming Woman: A Novel Based on the Life of the Infamous Feminist, Victoria Woodhull + Â£17.93 

The Boys in the Boat: Nine Americans and Their Epic Quest for Gold at the 1936 Berlin Olympics + Â£22.60 

Starving Hearts (Triangular Trade Trilogy, #1) + Â£13.99 

Shakespeare's Sonnets + Â£20.66 

Set Me Free + Â£17.46 

Olio + Â£23.88 
        """

print("etape 5 :\n")

conversion_notes = {
    "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5
}

for livre in livres:
    titre = livre.h3.a["title"]
    classe_note = livre.find("p", class_="star-rating")["class"]
    # classe_note est une liste, ex: ["star-rating", "Three"]
    note = conversion_notes[classe_note[1]]
    print(f"{titre} — {note}/5")

# Exercie 5.3 =======================================================

print("\n============== EXERCICE 5.3 =====================\n")

for livre in livres:
    titre = livre.h3.a["title"]
    classe_note = livre.find("p", class_="star-rating")["class"]
    note = conversion_notes[classe_note[1]]
    if int(note) >= 4 :
        print(f"{titre} - {note}/5")
"""
Sharp Objects - 4/5
Sapiens: A Brief History of Humankind - 5/5
The Dirty Little Secrets of Getting Your Dream Job - 4/5
The Boys in the Boat: Nine Americans and Their Epic Quest for Gold at the 1936 Berlin Olympics - 4/5
Shakespeare's Sonnets - 4/5
Set Me Free - 5/5
Scott Pilgrim's Precious Little Life (Scott Pilgrim #1) - 5/5
Rip it Up and Start Again - 5/5
"""