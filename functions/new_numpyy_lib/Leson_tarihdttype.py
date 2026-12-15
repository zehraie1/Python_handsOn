import numpy as np


if __name__ == '__main__':

    np.array(['2000-05-15'], dtype='datetime64[Y]')  # ['2000']
    np.array(['2000-05-15'], dtype='datetime64[M]')  # ['2000-05']
    np.array(['2000-05-15'], dtype='datetime64[D]')  # ['2000-05-15']

    #datetime64 → bir tarih, takvimde bir nokta. Örnek: "1 Ocak 2023"
#   timedelta64 → bir süre, iki tarih arasındaki mesafe. Örnek: "30 gün"

baslangic = np.datetime64('2023-01-01')       # tarih
sure = np.timedelta64(30, 'D')                # süre: 30 gün

print(baslangic + sure)                       # tarih + süre = yeni tarih → 2023-01-31

bitis = np.datetime64('2023-03-01')
sure2=bitis - baslangic                   # tarih - tarih = süre → 59 days
print(sure2)
print(f'sure2---> {sure2}')
print(baslangic)
print(bitis)
print(sure)

#Exercise
#fiyatlar = np.array(['12.5', '8.0', '20.75']) metin olarak geldi. Bunları sayıya çevir ve toplamını bul.
fiyatlar = np.array(['12.5', '8.0', '20.75'])
fiyatlar_sayisal = fiyatlar.astype(float)
toplam = np.sum(fiyatlar_sayisal)
print(f"Toplam fiyat: {toplam}")  # Toplam fiyat: 41

#3.8, 1.2, 9.9] dizisini int'e çevir. Sonucu tahmin et, sonra kontrol et.
dizin = np.array([3.8, 1.2, 9.9])
dizin_int = dizin.astype(int)
print(dizin_int)  # [3 1 9]  → float'tan int'e dönüşümde ondalık kısım atılır, yuvarlama yapılmaz.

##3.8, 1.2, 9.9]  yuvarla ve int'e çevir. Sonucu tahmin et, sonra kontrol et.
dizin_yuvarla = np.round(dizin).astype(int)
print(dizin_yuvarla)  # [4 1 10]  → float'tan int'e dönüşümde önce yuvarlama yapılır, sonra ondalık kısım atılır.

#[0, 1, 0, 7, 0] dizisini bool'a çevir. Kaç tane True var?
dizin_bool = np.array([0, 1, 0, 7, 0])
dizin_bool = dizin_bool.astype(bool)
print(dizin_bool)  # [False  True False  True False]
true_count = np.sum(dizin_bool)
print(f"True sayısı: {true_count}")  # True sayısı: 2

#!!!DIKKAT: np.sum() fonksiyonu, bool dizilerinde True değerlerini 1, False değerlerini ise 0 olarak sayar. Bu nedenle, np.sum(dizin_bool) ifadesi, dizideki True değerlerinin sayısını verir.

notlar = np.array([80, 45, 62, 30, 90])
notlar[notlar > 50]           # [80 62 90]  → notların kendisi
last_sum= np.sum(notlar[notlar > 50])   # 80 + 62 + 90 = 232
print(f"Last sum: {last_sum}")
#bool dizisi oluştur. 50'den büyük olanlar True, diğerleri False olsun. Kaç tane True var?
bool_dizi = notlar > 50
print(bool_dizi)  # [ True False  True False  True]
true_count = np.sum(bool_dizi)
print(f"True sayısı: {true_count}")  # True sayısı: 3‹›

# dates
date = np.array(['2023-01-01', '2023-02-15', '2023-03-30'])
print((date).dtype)  # <U10  → unicode string of length 10
print(date)
new_dates= np.array(date, dtype='datetime64[D]')
print((new_dates).dtype)  # datetime64[D]
print(new_dates)  # ['2023-01-01' '2023-02

sure = new_dates[1] - new_dates[0]
print(sure)  # 45 days  → iki tarih arasındaki farkı verir›

#ONLY months
dates = np.array(['2023-01-01', '2023-02-15', '2023-03-30'], dtype='datetime64[M]')
print(dates)  # ['2023-01-01' '2023-0215' '2023-03-30']
