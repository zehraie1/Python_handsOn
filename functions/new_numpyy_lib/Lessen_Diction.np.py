import numpy as np

ogrenciler = {
    "Ali": 72,
    "Ayşe": 45,
    "Can": 88,
    "Deniz": 50,
    "Ece": 30
}


if __name__ == '__main__':
    for isim in ogrenciler.keys():
        print(isim)  # sadece isimler

    for puan in ogrenciler.values():
        print(puan)  # sadece puanlar

    for isim, puan in ogrenciler.items():
        print(isim, puan)  # ikisi birden

        #İstersen for a, b in ... da yazabilirsin.