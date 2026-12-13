# SORU 2
#  Kullanıcıdan yaş bilgisisni input() ile iste 
# daha sonra yaşın tipini ekrana bas ve 5 yıl sonraki sonucu yazdır
# yaşın tipi int olmalı bilgine

yas=input("Bir sayi girin: ")
print(yas)
print(type(int(yas)))
yasbes=int(yas)+5
print("5 yil sonunda yasiniz ")
print(yasbes)

# print("5 yil sonnunda yasiniz:",yasbes) Bu şekil doğrusu + değil , ileymiş
# Bir sayi girin: 25
# 25
# <class 'int'>
# 5 yil sonunda yasiniz 
# 30