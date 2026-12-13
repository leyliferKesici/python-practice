"""
Kullanıcıdan vize final
kullanıcı adına göre ortalma, ad değeri
hepsi ayrı fonksiyonlarda olmalı
"""
def kullanici_sorgula(kullanici):
    aranan=input("Lutfen ortalamasini sorgulamak istediginiz ogrenciyi giriniz: ")
    if(aranan == kullanici):
        ort1,ort2=ort(vize,final)
        print(f" {kullanici} kisisinin ortlamasi: {ort1} ve harf notu: {ort2}")
    else:
        print("{kullanici} ogrenci bulunamadi.")
def not_alim(student_name):
    global vize,final
    vize=float(input(f"{student_name} adina vize notunu giriniz: "))
    final=float(input(f"{student_name} adina final notunu giriniz: "))
def ort(vize,final):
    ort1=(vize*0.4)+(final*0.6)
    if(ort1>=90):
        ort2="AA"
    elif(ort1>=85):
        ort2="BA"
    elif(ort1>=80):
        ort2="BB"
    elif(ort1>=75):
        ort2="CB"
    elif(ort1>=70):
        ort2="CC"
    elif(ort1>=65):
        ort2="DC"
    elif(ort1>=60):
        ort2="DD"
    else:
        ort2="FF"
    return ort1,ort2
kullanici=input("Lutfen notlari girilecek ogrenciyi girini: ")
not_alim(kullanici)
kullanici_sorgula(kullanici)
