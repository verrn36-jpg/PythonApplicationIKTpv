#n = int(input(" Mitu torni peaksin joonistama (1-9) :"))
#for i in range(n):
#    print ("  Ä ")
#    print (" / \\ ")
#    print (" | | ")
#    print ( "  _ ")
#    print ()


#M = float(input("Sisesta kanga pikkus meetrites => "))
#user = input("Kas soovid lõigata tükke? (jah/ei) => ").capitalize()
#if user.isalpha() and user == "Jah":
#    alles = M
#    print(f"Kangas on {alles} meetrit pikk.")
#    tükk = float(input("Sisesta lõigatava tüki pikkus => "))
#    if tükk > 0:
#        if tükk <= alles:
#            alles -= tükk
#            print(f"Lõigati {tükk} meetrit. Alles on {round(alles, 2)} meetrit.")
#        else:
#            print("Materjali ei ole piisavalt!")
#    else:
#        print("Tüki pikkus peab olema positiivne arv!")
#    print("Aitäh, programm lõpetatud.")
#elif user.isalpha() and user == "Ei":
#    print("Lõikamist ei toimu. Head aega!")
#else:
#    print("Vigane sisend!")

#import random 
#print(" Arvutame aasta keskmise kulu.")
#kokku = 0
#for kuu in range(1,13):
#    kuu_summa = 0
#    for i in range(5): #vähemalt 5 kulu
#        kulu = random.randint(10,500) 
#        kuu_summa += kulu
#        print(f"{kuu}. kuu kulud kokku:(kokku)  eurot")
#        kokku += kuu_summa
#        keskmine = kokku / 12
#        print(f"Aasta keskmine kuukulu on {keskmine:.2f} eurot")

