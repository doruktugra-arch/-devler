for i in range(99):
    print(i)
#0'dan 10'a kadar olan sayıları alt alta sırayla yazar.

for i in range(20):
    for j in range(10):
        print("j for: " + str(i))
#0'dan 20'ye kadar her bir sayıyı 10 defa tekrarlayacak şekilde ekrana yazar.

n = 20
for i in range(n):
    for j in range(n):
        print(str(i) + " * " + str(j) + " = " + str(i*j))
#0'dan 20'ye kadar her bir sayıyı 0'dan 20'ye kadar çarparak ekrana yazar.

def EkranaYazma():
    print("Tugra")
EkranaYazma()
#Ekrana "Tugra" yazar.

EkranaYazma=5
print(EkranaYazma)
#Ekrana "5" yazar.

def IcerdenDisari():
    sayi=6
    return sayi

sayi2=7
sayi3=3
print(str(sayi2+sayi3)) #sayi2 ile sayi3 toplar (7+3=10).
print(str(sayi2+IcerdenDisari()))   #sayi2 ile IcerdenDisari yi toplar (7+6=13).

def Toplama(sayi1,sayi2):
    Toplama=sayi1+sayi2
    print(str(Toplama))
Toplama(5,7)
#Toplama ögesini sayi1 ile sayi2 nin toplamına eşitliyor. (5+7=12)

def Ustalma(taban,ust):
    sonuc=1
    for i in range(ust):
        sonuc=sonuc*taban
    print(sonuc)
Ustalma(2,3)
#girilen taban ve ust sayılarını alıp tabanı ust kadar çarparak ekrana yazar.





def REUstalma(taban,ust):
    if ust==0:
        return 1
    elif ust==1:
        return taban
    else:
        return taban*REUstalma(taban,ust-1)
print(REUstalma(1,3))
#Üst alma işlemini İf else ile yapar.

def REFaktoriyel(sayi):
    if sayi == 0 or sayi == 1:
        return 1
    else:
        return sayi * REFaktoriyel(sayi-1)
print(REFaktoriyel(7))
#7 sayısının Faktoriyelini alıyor.

dizi = [2,5,8,1]
dizi[0]
dizi[3]

for i in range(4):
    print(dizi[i])
len(dizi)
#dizi içindeki sayıları alt alta ekrana yazar.




for i in range(len(dizi)):
    print(dizi[i])
#dizinin tamamını ekrana yazar.

dizi = [5,9,6,4,8,3,7,1]
dizi.sort()
print(dizi)
#dizideki sayıları KÜÇÜKTEN BÜYÜĞE sıralar.

dizi = [5,9,6,4,8,3,7,1,-3,-2]
dizi.sort(reverse=True)
print(dizi)
#dizideki sayıları BÜYÜKTEN KÜÇÜĞE sıralar.











def IkiliArama(liste, aranan):
    bas = 0
    son = len(liste) - 1

    while bas <= son:
        orta = (bas + son) // 2

        if liste[orta] == aranan:
            return orta  # Sayı bulundu, konumunu (indeksini) döndür
            
        elif liste[orta] < aranan:
            bas = orta + 1  # Aranan sayı daha büyük, sağ tarafa bak
            
        else:
            son = orta - 1  # Aranan sayı daha küçük, sol tarafa bak

    return -1  # Sayı listede yoksa -1 döndür