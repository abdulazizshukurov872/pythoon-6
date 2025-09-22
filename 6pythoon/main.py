son1=16
son2=2
if son1 > son2:
   print (f"{son1}:eng kattasi ")
elif son2 > son1:
   print(f"{son2}:eng kattasi")

yosh = int(input("Yoshingizni kiriting: "))
if yosh >= 18:
    print("Balog‘at yoshiga yetgansiz.")


son1 = 5
son2 = 10
if son1 > 5 and son2 > 10:
    print(True)
else:
    print(False)

ism=input("Ismingizni Kiriting:").strip().capitalize()
yosh=int(input("YOSHINGIZNI KIRITING:"))
if ism=="Ali"and yosh > 18:
    print("Xush kelibdiz,Ali")


   
son1 =10
son2 =20
son3 =30 
ortacha = (son1 + son2 + son3) / 3
print(F"O'rtacha qiymat:{ortacha}")
