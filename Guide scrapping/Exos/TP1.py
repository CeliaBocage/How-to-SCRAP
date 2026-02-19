from bs4 import BeautifulSoup
import requests
import time # -> Part 2
import csv # -> Part 3

# A modifier pour avoir un URL en parametre c'est mieux
URL = "http://books.toscrape.com/"
response = requests.get(URL)
SOUP = BeautifulSoup(response.text, "html.parser")

def infos():
    print(response.text[:1000])
    
                # ======
                # PART 1
                # ======

def scraper():
    library = SOUP.find_all("article", class_="product_pod")

    for book in library :
        title = book.h3.a["title"]
        price_txt = book.find("p", class_="price_color").text
        mark = book.find("p", class_="star-rating")["class"]
        # conversion du prix en float
        price = price_txt[2:]

        print(f"------------------\n"
              + f"TITRE DU LIVRE ==== {title} \n"
              + f"PRIX DU LIVRE ===== {price} £\n"
              + f"NOTE DU LIVRE ===== {mark} \n")
        
        # ======
        # PART 2
        # ======

def loop_scrapper(url : str, page_number : int):
    response_loop = requests.get(url)
    SOUP_LOOP = BeautifulSoup(response.text, "html.parser")    
    library_complete = SOUP.find_all("article", class_="product_pod")
    book_number = 0

    M = [] # ajout part3 (je sais c'est pas opti)

    for book in library_complete :

        book_number += 1

        title = book.h3.a["title"]
        price_txt = book.find("p", class_="price_color").text
        mark = book.find("p", class_="star-rating")["class"]
        # conversion du prix en float
        price = price_txt[2:]
        print(f"debug {price}")

        M.append([title, price_txt, mark])

        print(f"------------------\n"
              + f"TITRE DU LIVRE ==== {title} \n"
              + f"PRIX DU LIVRE ===== {price} £\n"
              + f"NOTE DU LIVRE ===== {mark} \n")
        
        #Print de l'avancee pour savoir ou on en est c'est important
        print(f"Page {page_number}/50 === {book_number} livres recups\n")

        #temps de securite pour pas etre bloquee IP par le site : C'EST LA BASE DE LA SECURITE
        time.sleep(0.5)
    return M

# Fonction d'appel
def iterate():
    pn = 1
    ANS = []

    while pn <= 50 :
        url = f"http://books.toscrape.com/catalogue/page-{pn}.html"
        M = loop_scrapper(url, pn)
        ANS = ANS + M
        pn += 1 # note a moi meme : arrete d'oublier l'incrementation
        time.sleep(1)
    print("========= ALL BOOKS READ ========")

    return ANS

            # ======
            # PART 3
            # ======

def export_csv(M):
    with open('resultats.csv', 'w', newline="", encoding="utf-8") as TP1_csvfile:
        fieldnames = ['TITRE', 'PRIX', 'NOTE']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for e in M :
            titre = e[0]
            price = e[1]
            mark = e[2]

            writer.writerow({'TITRE': titre, 'PRIX': price, 'NOTE': mark})

        print("CSV exported")

            # ======
            # PART 4
            # ======

def get_link():
    lib = SOUP.find_all("article", class_="product_pod")

    link_list = []

    for book in lib :
        link = book.h3.a["href"]
        # print(f"YAAAAOOOOOOAAAAAAAAAY {link}")
        link_list.append(list)
    return link_list

def exemple_exemple_de_page(link):
    res = requests.get(URL)
    print(res.text[:2000])



# ============================= MAIN ============================



def main():
        # intro
    # infos()
        # part 1
    # scraper()
        # part 2 mais utile a part 3
    # M = iterate()
        # part 3
    # export_csv(M)
        # part 4
    Link_List = get_link()
    exemple_exemple_de_page(Link_List[0])



if __name__ == "__main__":
    main()