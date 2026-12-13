""""
user defined (kullanıcı tanımlı) fonksiyonlar
 kendi fonksiyonumuz
 parametre
 return
 print vs return
 birden fazla output
 varsayılan ve keyword parametreleri
 docstring nedir
"""
#fonksiyon tanımlama
# def fonksiyon_adi():
#     kod_blok

#Fonksiyon tanımlama 
def selamla():
    print("Merhaba")
#Fonksiyonu çağırmak
selamla()

#Parametre kullanımı
def selamla(isim):
    print(f"Merhaba Ben {isim} akilli asistaniyim")

selamla("Turkiye Yapay Zeka Akademisi")

#birden fazla parametre
def selamla(isim,cumle):
    print(isim+  " "+ cumle)
selamla("Leyliferin","akilli asistani size merhaba diyor.")

#return kullanımı
def toplama(a,b):
    return a+b
a=input("Toplamak istediginiz 1.sayiyi giriniz: ")
b=input("Toplamak istediginiz 2.sayiyi giriniz: ")
print("Sonucunuz: ",toplama(int(a),int(b)))

#birden fazla değe döndğrme
def hesaplama(x,y):
    toplam=x+y
    carpim=x*y
    return toplam,carpim
toplam,carpim=hesaplama(81,5)
print(f"Toplam: {toplam}")
print(f"Carpim: {carpim}")

#varsayılan parametre
def selam(isim,mesaj):
    print(f"{isim} {mesaj}")
selam("Leylifer","Selam")
def selam(isim,mesaj="Selam"):
    print(f"{isim} {mesaj}")
selam("Leylifer")

#keyword argüman
def selam(isim,yas,meslek,c,lr,epoch):
    """
    Docstring:
    Yapay zeka ajanlarının ne yapacaklarını bu kısm a göre planlanır
    ****Yani yapay zeka kodu okurken bu kısımı okurken eğer bun isteniyorsa bu kısma girer
    Description: bu fonksiyon selamlama yapar
    Input:
     isim(str):Kullanıcının ismi
     yas(int): Kulllannıcının yasi
     meslek,
     c,
     lr,
     epoch
    Output:None
    """
    print(isim,yas,meslek,c,lr,epoch)
selam(isim="Leylifer",yas="35",meslek="Muhendis",c=0.001,lr=0.01,epoch=100)

#type hint (modern python)
def toplam(a: int,b:int) -> int:
    #Veri tipini yazmak önemli karışıklığın ve kodun okunmasını kolaylaştırır
    return a+b

print(toplam(5,6))

#fonksiyon içinde fonksiyon
def fonksiyon1():
    print("Fonksiyon 1 çalıştı")
    def fonksiyon2():
        print("Fonksiyon 2 çalıştı")
    fonksiyon2()
print(fonksiyon1())

def kare(sayi):
    kare=sayi**2 #x*x
    return kare
def yazdir(sayi):
    print(kare(sayi))
yazdir(5)