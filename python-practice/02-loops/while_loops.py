# Koşul doğru olduğu müddetçe çalışır
i=0
while i<5:
    print(i)
    i+=1#i=i+1
#i<5 koşulu doğru olduğu sürece bu döngüyü çalıştırmaya devam et
print(f"i:{i}")

sayac=1
while sayac<=3:
    print("merhaba")
    sayac+=1

i=0
while i<10:
    if i%2==0:
        print(f"cift:{i}")
    i+=1

giris=""
while giris != "q":
    giris=input("Cikmak icin q tusuna basiniz")
    print(f"Kullanicinin mesaji: {giris}")
#basit chatbot örneği(LLM)
giris=""
while giris != "q":
    giris=input("Cikmak icin q tusuna basiniz")
    print(f"Kullanicinin mesaji: {giris}")

    #chatbot soruyu gönder
    # chatbot bize cevabı return eder
    # chatbotun cevabını ekrana yazdırıyoruz
    print("chatbot: merhaba")
