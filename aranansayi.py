def SelectionSort(sayilar):
    for i in range(len(sayilar)):
        #print(sayilar(i))
        enkucuk = sayilar[i]
        indis = i
        for j in range(i+1,len(sayilar)):
            #print(sayilar[j])
            if enkucuk > sayilar[j]:
                enkucuk = sayilar[j]
                indis = j
        sayilar[i],sayilar[indis] = sayilar[indis],sayilar[i]
    return sayilar

import random
liste = [random.randint(1,100) for _ in range(20)]

liste = SelectionSort(liste)
aranansayi = 78
for i in range(len(liste)):
    if aranansayi == liste[i]:
        print("aranan değer Listenin içinde var")

def SiraliArama(liste, aranansayi):
    for i in range(len(liste)):
        if aranansayi == liste[i]:
            print("aranan değer Listenin içinde var")
            return i
            break
    else:
        print("aranan değer Listenin içinde yok")
        return -1
        
def IkiliArama(liste, aranansayi):
    if len(liste) >= 1:
        if aranansayi == liste[len(liste)//2]:
            print("Aranan değeri bulduk")
            return len(liste)//2
        elif aranansayi < liste[len(liste)2]:
            IkiliArama(liste[:len(liste)//2], aranansayi)
        elif aranansayi > liste[len(liste)//2]:
            IkiliArama(liste[len(liste)//2:], aranansayi)
        else:
            print("aranan değer listede yok")
            return -1
aranansayi = 78
IkiliArama(liste, aranansayi)