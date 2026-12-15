import numpy as np



if __name__ == '__main__':
 print(np.random.randint(0, 5))
 print(np.arange(1,10,2))

 zar = np.random.randint(1, 7)
 print(f"zar= {zar}" )

 #rand: 0 ile 1 arasında rastgele ondalıklı sayı
 print(np.random.randn(3,4))

 #3. randn: Sadece 0 ile 1 arasıi
print(" number")
print(np.random.rand())  # örnek: 0.7364...

#choice
print(np.random.choice([10, 20, 30, 40]))   # 10, 20, 30 ya da 40

isimler = ["Ali", "Ayşe", "Can", "Deniz"]
print(np.random.choice(isimler))


#2. seed: rastgeleliği tekrarlanabilir yapmak

np.random.seed(42)
print(np.random.randint(0, 100, size=3))   # [51 92 14]

np.random.seed(42)
print(np.random.randint(0, 100, size=3))   # [51 92 14] ← aynısı!

#1 ile 6 arasında 20 zar atışı üret. Kaç kere 6 geldiğini say. (İpucu: == 6 ve np.sum.)
zar = np.random.randint(1, 7,size=20)
print(f"zar= {zar}" )
print(f"6 sayısı: {np.sum(zar == 6)}")

#1 ile 100 arasında rastgele bir sayı üret ve yazdır. Kodu 3 kere çalıştır. Her seferinde değişiyor mu?
for i in range(3):
 sayi = np.random.randint(1, 101)
 print(f"{i+1}. sayi: {i}")

#### SEED Ile ayni secenegi cagirim
 for i in range(3):
     np.random.seed(42)
     print(np.random.randint(1, 101))
 # 52
 # 52
 # 52   ← hep aynı

 #np.linspace(başlangıç, bitiş, kaç_tane)

 print(np.linspace(0, 10, 5))
 # [ 0.   2.5  5.   7.5 10. ]

 #["kırmızı", "mavi", "yeşil"] listesinden 10 kere rastgele renk seç.

 #5 kişilik bir sınıftan tekrarsız 2 kişiyi "nöbetçi" olarak seç.
 #np.random.rand(1000) ile 1000 sayı üret ve ortalamasını al. Sonuç neye yakın çıkıyor? Neden?
#np.random.randn(1000) ile aynısını yap. Ortalama neye yakın?

#np.random.randn(1000) ile aynısını yap. Ortalama neye yakın?

#Bonus: 30 öğrenci için 0–100 arası rastgele not üret. Bunları reshape ile 5×6'lık bir tabloya çevir ve tablonun shape, size ve dtype değerlerini yazdır.


#Özetle: Eleman sayısına dikkat et, doldurma sırasını bil, orijinali korumak istiyorsan .copy() kullan.


a = np.arange(6).reshape(2, 3, order='F')
print(a)
print(a[:, 0])   # 1. sütun → [0 1]
print(a[:, 1])   # 2. sütun → [2 3]
print(a[:, 2])   # 3. sütun → [4 5]
print("Fark")
b = np.arange(6).reshape(2, 3)
print(b)
print(b[:, 0])   # 1. sütun → [0 1]
print(b[:, 1])   # 2. sütun → [2 3]
print(b[:, 2])   # 3. sütun → [4 5]