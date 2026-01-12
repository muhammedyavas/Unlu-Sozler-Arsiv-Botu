import time
import requests
from bs4 import BeautifulSoup
import pandas as pd
base_url = "https://quotes.toscrape.com"
current_url = base_url
liste = []
sayfa_sayisi = 1
print("Veri çekme işlemi başladı...")
while True:
    print(f"şu an taranıyor: sayfa {sayfa_sayisi}...")
    link = requests.get(current_url)
    soup = BeautifulSoup(link.content,"html.parser")
    kitaplar = soup.find_all("div",class_="quote")
    for kitap in kitaplar:
        söz = kitap.find("span",class_="text").text
        yazar = kitap.find("small",class_="author").text
        liste.append({"yazar":yazar,"söz":söz})
    next_btn = soup.find("li", class_="next")
    if next_btn:
        next_link = next_btn.find("a")["href"]
        current_url = base_url + next_link
        sayfa_sayisi +=1
        time.sleep(1)
    else:
        print(f"Son sayfaya gelindi ({sayfa_sayisi}. Sayfa). Döngü bitiriliyor.")
        break
tablo = pd.DataFrame(liste)
tablo.to_excel("yazarlar_sözleri.xlsx", index=False)
print(f"\nİŞLEM TAMAM! Toplam {len(liste)} adet kitap çekildi.")