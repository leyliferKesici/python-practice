#break kavramı
 #---Döngüyü tamamen durdurmak için kullanılır
 #---Koşul sağlandığından döngüdem çıkar ve bir daha döngüye girmez
for i in range(10):
   if i==5:
      break
   print(i)
#continue kavramı
#---- O amki turu atlayıp bir sonraki tura geçer
for i in range(8):
   if i==5:
      continue
   print(i)
#pass kavramı
#-----Henüz kod yazmadığımız yerde boş bırakmak için kullanılır
#-----Burada program hata yapmaz ama hiçbir işlem yapılmaz
if True:
   #burayı sonra doldur
   pass
for i in range(3):
   if i==1:
      pass
      #todo: eğer 1 ise buraya bir şeyler yap
   print(i)
#nested yapılar:
#-----Yapıların birbirinin iiçinde olması 
#-----if içerisinde if 
#-----for içerisinde if gibi

#for içerisinde if
for i in range(5):
   if i%2==0:
     print(i)

for i in range(3):
   for j in range(2):
      print(f"i:{i},j{j}")



