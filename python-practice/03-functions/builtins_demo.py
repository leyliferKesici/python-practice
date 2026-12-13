"""
Fonksiyon nedir
bir fonksiyon genellikle bir girdi değeri alır vhe bir sonuç,çıktı ortaya koyar
input,output

Kahve makinesi:
 kahve türünüü alır(input)
 kahveyi hazırlar(işlem)
 kahveyi verir(output)
girdi -> işlem -> çıktı
1) build in functions: pythonda tanımlı fonksiyonklar
2) user defined functions: developer tanımlar

"""
#print: ekrana çıktı üretir
print("Merhaba")
"""
girdi -> işlem -> çıktı
"merhaba" -> print -> ekrana yazı basılması
"""

#len: bir veri yapısının uzunluğunu verir
liste= [1,2,3]
print(len(liste))
"""
girdi:liste
işlem: eleman sayısının hesaplanması
çıktı: 3
"""
#type: bir değişkenin veri tipini verir
x=3.14
print(type(x))

#veri tipi dönüşüm fonjksiyonları: int(),float(),str() gibi
sayi="10"
print(int(sayi))
#sum(),max(),min()
sayilar=[1,2,3,52]
print(sum(sayilar))#sayilar listesindeki değerlerin toplam değerini ekrana yazdırır
#abd()
x=-8
print(abs(x))
#round()
x=3.456829
print(round(x,3))#virgülden sonraki 3 basamağı yazılmasını sağlar
#sorted
sayilar=[5,3,7,1,9,2]
print(sorted(sayilar))#küçükten büyüğe listeyi ekrana yazdırır

#machine learning -> sınıflandırma -> sklearn fit()

#derin öğrenme -> tahmin -> tensorflow predict()
