#değişken kavramı
#int, float,string
#type fonksiyonu, veri tipi kontrolü
""""(Buna doc string deniliyormuş)
değişken kavramı
int, float, string
type fonksiyonu 
veri tipi kontrolü ve tip dönüşümleri
listeler
 indeksleme ve sliting
 list metotları
tuple
sözlük(dictionary
veri yapıları arasındaki farklar)
"""""
yas=35
kisi_sayisi=5
#zam uygulaması
birim_fiyat=100
yuzde=int(input("Zam oranını giriniz: "))
print(yuzde)
zamli=birim_fiyat+(birim_fiyat*yuzde/100)
print("Zamli fiyat: ", zamli)
# ctrl+z geri alma
# ctrl+ö ne kadar paragraf alsanda hepsinin önüne # koyuyor
pi=3.14
print(pi)
#yuvarlama
sonuc=round(pi)
print(sonuc)
# gelen ürüne kvk sını hesaplamak
fiyat=float(input("Ürünün fiyatını giriniz: "))
print(fiyat)
kdv=fiyat+fiyat*0.18
print(kdv)
isim="omer"
print(isim)
isim2=isim+" OMER"
print(isim2)
print(str(yas)+isim2) #Burada int cinsini stringe çevirdik

print("Benim yasim "+str(yas)+"adim "+isim)
print(isim[2])
# string metotları
metin="PyThoN"
metin_kucuk=metin.lower()
print(metin_kucuk)
# Bir metnin yapay zekaya hazır hale getirmeye ön işlem bundan önce büyük kğçğk algısında bunu kullancağız
metin_uzunlugu = len(metin)
print(metin_uzunlugu)
print(metin.replace("o","O"))
# veri tipi kontrolü
x=10
print(type(x))
x="25"
print(int(x))
print(type(int(x)))
sayi=input("Bir sayi giriniz: ")
print(sayi)
print(type(sayi))
# Liste birden fazla veriyi bir arada tutmak için kullanılır
sayilar=[1,25,64,8]
print(sayilar)
print(sayilar[2])
print(len(sayilar))
print(sayilar[0:3]) 
# ilk üç elemanı verir
print(sayilar[:3])
# aynısı
print(sayilar[3:0])
sayilar = [1,2,3]
sayilar.append(4)
print(sayilar)
# eklme yapıldı
sayilar.insert(1,5)
print(sayilar)
sayilar.remove(5)
print(sayilar)
sayilar.pop()
# listenin son elemanını siler
print(sayilar)
sayilar[0]=9
print(sayilar)
# tuple değiştirilmesini istemediğimiz verileri belirlemekte kullanırız
kordinat=(10,20)
renkler=("kırmızı","mavi","yesil")
# liste vs tuple
liste=[1,2,3]
liste[0]=99
print(liste)

tup=(1,2,3)
t=(10,20,30)
print(t[1])
print(t[-1])#3
print(t[1,3])
x=(5)
print(type(x))#int
x=(5,)
print(type(x))#tuple
kordinat=(10,20)
x,y=kordinat
print(x)
print(y)
# bir fonksiyon birden fazla değer döndğürürse tuple ile return ettiririz
print(renkler.count("mavi"))
print(renkler.index("sari"))
# sözlük(dictionary)
ogrenci={
    "isim": "ali",
    "yas": 25,
    "bolum" :"bilgisayar"
}
print(ogrenci)
print(ogrenci["isim"])
print(ogrenci["yas"])
ogrenci["not"]=85
print(ogrenci)
ogrenci["yas"]=26
print(ogrenci)
del ogrenci["bolum"]
print(ogrenci)
# anahtar ve değerleri almak
print(ogrenci.keys())
print(ogrenci.values())
print(ogrenci.items())
# set 
sayilar={1,2,3,4}
print(sayilar)
# set tekrar edilen elemanlar
sayilar={1,2,3,4,4}
print(sayilar)
# Aynı olan elemanları tekrarlamaz!!

# set özellikleri 
# setler sıralı değildir yani indisleri yoktur
# print(sayilar[2]) TypeError: 'set' object is not subscriptable

# listeyi set e çevirme
liste =[1,2,3,4,4]
benzersiz=set(liste)
print(benzersiz)

# set eleman ekleme
sayilar.add(5)
print(sayilar)

# set eleman silme
sayilar.remove(3)
print(sayilar)

# setin kullanım alanalraı
a={1,2,3}
b={3,4,5}
print(a.union(b)) # birleşim
print(a.intersection(b)) # kesişim
print(a.difference(b)) # fark 

# Veri yapıları arasındaki farklar: liste, tuple, sözlük, set


