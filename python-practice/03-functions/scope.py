"""
Scope(local ve global)
 -Bir değişkenin nerede erişişilebilir olduğunu belirler
 -Bir değişken nerede tanımlıysa orada çalışılabilir, kullanılabiliri
"""

#local(yerel) değişken: fonksiyon içinde tanımlanana değişken
#Fonksiyoda tanımlı ve sadece orada kullanılabilir
def test():
    x=10
    print(f"Fonnksiyon içi: {x}")
test()
# print(x) NameError: name 'x' is not defined
#Bu ksıımda x in tanımlanmamış oluyor 
#Çünkü biz x i fonksiyon içinde tanımladık 

#global(yerel,genel) değişken: fonksiyonun dışında tanımlanır ve fonksiyon içinde tanımlanmıştır
x=15
def test():
    print(f"Fonksiyon ici: {x}")
test()

#aynı isimli değişkenler
x=11
def fonk():
    x=5
    print(f"Fonksiyon ici: {x}")
fonk()
print(f"Fonksiyon disi: {x}")

#global anahtar kelimesi
x=11
def test():
    x=5
test()
print(x)#9

x=11
def test():
    global x#gloabali kullanılmamasıjnı tavsiye ediyorlar
    x=5 
    # local -> global
test()
print(x)#5
