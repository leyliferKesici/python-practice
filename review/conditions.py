# if else
# for
# while
# do while
# struct, case, define
# Bunlara kontrol yapıları denir 
# -programın çalışmasını koşula bağdaştırmak istendiğinde 


#if koşul sağlanıyorsa kodu çalıştırır
sayi=10
if sayi>0:
    print("Sayi pozitif")
#Boşluk bırakmak zorunlu c dilinde süslü parantez koyduğumuzdan sıkıntı olmazdı ama bunda sıkıntı çıkarıyor

#if else koşul sağlanmıyorsa else yapısındaki kod çalıştırılır
sayi=int(input("Sayi giriniz: "))
if(sayi%5==0):
    print("Sayi 5 e bolunur") 
else:
    print("Sayi 5 e bolunmez") 

#if elif else
ogrenci_not=input("Ogrenci notunu girin: ")
if ogrenci_not>=85:
    print("A")
elif ogrenci_not>=70:
     print("B")
elif ogrenci_not>=50:
     print("C")
else:
    print("F")
# Mantıksal operatörler
yas=20
ogrenci=True #boolean
#Hem öğrenci hem de yaşı 18den küçüklere öğrenci indirimi uygula
if(ogrenci==True and yas<18):
    print("Ogrenci indirimi uygulandı")
elif(ogrenci==True or yas>=18):
    print("Ogrenci indirimi uygulanmadı")
else:
    print("Indirimi uygulanmadı")
meyveler=["elma","armut","muz"]
if "elma" in meyveler:
    print("Elma meyvelerin arasinda")
#strok kontrol örneği
meyveler=["elma","armut","muz"]
urun=input("Meyve giriniz: ")
if urun in meyveler:
    print("Meyve stokta var")
else:
    print("Meyve stokta yok")