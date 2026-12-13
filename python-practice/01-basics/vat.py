# SORU 3
#  Bir ürün fiyatı (float) alalım. %18 kdv hesaplayalım.
#  Toplam fiyatı 2 basamak olacak şekilde yazdıralım.
fiyat=float(input("Urun fiyatini giriniz: "))
kdv=fiyat*0.18
yeniFiyat=fiyat+kdv #fiyat*1.18 aynı olay
print("Son fiyat ",round(yeniFiyat,2))
print("%.2f" % yeniFiyat)