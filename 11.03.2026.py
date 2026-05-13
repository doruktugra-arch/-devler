
sayilar = [1,5,3,4,2]

for i in range(len(sayilar)):
    #print(sayilar[i])
    enkucuk = i
    indis = i
    for j in range(i+1,len(sayilar)):
        #print(sayilar[j])
        if enkucuk > sayilar[j]:
            enkucuk = j
    sayilar[i],sayilar[indis] = sayilar[indis],sayilar[j]
    print(sayilar)

def Selectionshort(sayilar):
    for i in range(len(sayilar)-1):
    #print(sayilar[i])
        enkucuk = sayilar[i]
        indis = i
    for j in range(i+1,len(sayilar)):
        #print(sayilar[j])
        if enkucuk > sayilar[j]:
            enkucuk = sayilar[j]
            indis = j
    sayilar[i],sayilar[indis] = sayilar[indis],sayilar[i]
    return sayilar
a = [8,6,4,23,15,74,5,-3]

b = Selectionshort(a)
print(b)

sayilar = [1,5,3,4,2]
for i in range(len(sayilar), 0, -1):
    #print(i)
    for j in range(0, i-1):
        #print(j)
        if sayilar[j]> sayilar[j+1]:
            sayilar[j],sayilar[j+1]= sayilar[j+1],sayilar[j]
        print(sayilar)

def Bubblesort(sayilar):
    for i in range(len(sayilar), 0, -1):
    #print(i)
        for j in range(0, i-1):
            #print(j)
         if sayilar[j]> sayilar[j+1]:
            sayilar[j],sayilar[j+1]= sayilar[j+1],sayilar[j]
    return sayilar

a = [8, 6, 4, 23, 15, 74, 5, -3]
b = Bubblesort(a)
print(b)