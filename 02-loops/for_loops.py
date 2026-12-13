# Döngü(loop)
# Bir işlemi tekrar tekrar yapammaızı sağlar
# Listedeki tüm elemanları yazdırmak
sayilar=[10,20,30]
#Listedeki her elamın 5 arttırmak için
for sayi in sayilar:
    print(sayi+5)
# range fonksiyonu ile for döngüsü
for i in range(5):#0,1,2,3,4
    print(i)
for i in range(1,7):#1,2,3,4,5,6
    print(i)
#for ile toplama işlemi
sayilar=[10,20,30]
toplam=0
for sayi in sayilar:
#Buradaki syi bizim var olan listedeki her hangi bir eleman bilgisayar arkada hep sıfırdan başlayıp ilerlediğinden bunun nedeni 
# şuan ileri mi geriye mi gidildiğini belirtmediğimizden dolayı başlangıcı 0.indistir
    print(sayi)
    toplam=toplam+sayi
print("Listedeki sayilarin toplami ",toplam)
#for if kullanımı
sayilar=[1,2,3,4,5,6]
for sayi in sayilar:
    if sayi%2==0:
        print(sayi)
#string üzerinden for döngüsü
kelime="ucanble"
for harf in kelime:
    print(harf)
#string yapılar direk listedir
# yani dizi diye düşün
