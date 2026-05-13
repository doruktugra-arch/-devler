#Bölüm A: Temel Çözüm (Zorunlu)
def ters_cevir(metin):
    ters_metin = ""
    sayac = 0
#Metni sondan başa doğru karakter karakter geziyoruz.
    for karakter in metin:
        ters_metin = karakter + ters_metin
        sayac += 1

    print(f"işlenen karakter sayısı (Bölüm A): {sayac}")
    return ters_metin

#Bölüm B: İndeks Kullanarak Çözüm (Zorunlu)
def ters_cevir_index(metin):
    ters_metin = ""
    sayac = 0
    #range() ile indeksleri tersten dolaşma
    #len(metin)-1'den başlar, -1'e kadar (dahil değil), -1 adım ile gider.
    for i in range(len(metin) - 1 , - 1 , - 1):
        ters_metin += metin[i]
        sayac += 1

    print(f"İşlenen karakter sayısı (Bölüm B): {sayac}")
    return ters_metin

#Bölüm C: While Dögüsü ile Çözüm (Zorunlu)
def ters_cevir_while(metin):
    ters_metin = ""
    sayac = 0
    index = len(metin) - 1

    while index >= 0:
        ters_metin += metin[index]
        sayac += 1
        index -= 1

    print(f"İşlenen karakter sayısı (Bölüm C): {sayac}")
    return ters_metin

#Bölüm E: Testler
test_verileri = [
    "a", "ab", "abc", "12345", "Python", "", "  ", "Veri Yapıları", "123abc", "!!!", "Bu uzun bir cümledir.", "BÜYÜK HARF", "küçük harf", "1a2b3c", "A" * 100
]

print("---TEST SONUÇLARI ---")
for veri in test_verileri:
    sonuc = ters_cevir(veri)
    print(f"Girdi: '(veri)' -> Çıktı: '(sonuc)'")
print("-" * 20)

#Bölüm F: Kullanıcıdan Girdi Alma
print("n--- Kullanıcı Etkileşimi ---")
kullanici_metni = input("Metin Giriniz: ")
print(f"Tersi: {ters_cevir_index(kullanici_metni)}")

