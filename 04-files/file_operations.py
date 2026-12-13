"""
Dosya işlemleri:
 dosyadan veri okuma
 dosyadan okunan verinin işlenmesi
 dosyaya veri yazma veya kaydetme
 with yapısı

Neden dosya işlemlerini kullanıyoruz?
 YZ veriden öğrenir
  Veri setlerini okumak dosya işlemleridir
Veriyi python ortamına yüklememiz ve işlememiz lazım bu nedenle dosylamayı yaparız

Dosya: verinin kalıcı olarak saklandığı yapılar:
 kullanıcı şlisteleri
 not kayıtları
 log dosyaları
 csv veri dosyaları
"""
#dosya açma ve okuma

dosya=open("ornek.txt","r",encoding="utf-8")
#read son kısımdaki ekleme türkçe karakterleri algılaması için
icerik=dosya.read()#tüm dosyayı,verileri okur
print(icerik)
dosya.close()#dosyayı kapatır

#satır satır okuma
dosya=open("ornek.txt","r",encoding="utf-8")
for satir in dosya:
    print(satir.strip())#strip boşlukları siler
dosya.close()

""" 
Yapay zekayla çevre bölgelerdeki restorantların yorumlarına göre 
hangisini ne için gitmemnin iyi olacağını söyleme işleminde bu verilerin dosya 
şeklinde olduğunu varsayarsak
ilk başta dosyadan istenilen veriler hariç diğer verileri temizleyip bunu farklı bir şekilde açması ve bunun üstünde tarama yaptıktan sonra 
istediğimize ulaşmamızı sağlar
"""
# dosya içeriğinin işlenmesi 
# okuduğumuz veri üzerinde işlem yapıcaz
dosya=open("ornek.txt","r",encoding="utf-8")
icerik=dosya.read()
dosya.close()

print(icerik)
yeni_icerik=icerik.upper()#Küçük olan harfleri büyük hale çevirip atadık
print(f"yeni_icerik: \n{yeni_icerik}")

#satır sayısı bulmak bub çok önemli kaç satır veri okutuyoruz bilmemeiz gerekli
dosya=open("ornek.txt","r",encoding="utf-8")
satirlar=dosya.readlines()#satır adedini satirlar değişkenine atadık
dosya.close()

print(f"Toplam satır: {len(satirlar)}")

#dosyaya yazma
dosya=open("yeni.txt","w",encoding="utf-8")
dosya.write("Merhaba Dünya\nPythone Öğreniyoruz")
dosya.close()

#oku-> işle-> kaydet 
#veri mühnedisi elindeki karmaşık,düzensiz 
# veriyi anlamlı düzenli hale getirir
dosya=open("ornek.txt","r",encoding="utf-8")
icerik=dosya.read()
dosya.close()

yeni_icerik=icerik.upper()

dosya=open("yeni_icerik.txt","w",encoding="utf-8")
dosya.write(yeni_icerik)
dosya.close()

#with yapısı:dosya otomatik kapanır, hata olsa bile kapanır,
# daha temiz bir kod elde etmemizi sağlar
with open("ornek.txt","r",encoding="utf-8") as dosya:
    icerik=dosya.read()
    print("with yapısı: ",icerik)
    #otomatik şekilde kendiliğinden kapanıyor

#with ile yazma
with open("with_dosya_yazma.txt","w",encoding="utf-8") as dosya:
    dosya.write("with ile yazma işlemi gerçekleştirildi")

