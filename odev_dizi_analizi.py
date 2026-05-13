# Dosya adı: odev_dizi_analizi.py
# Ders: Veri Yapıları ve Algoritmalar
# Konu: Dizi Analizi Programı

def main():
    # ==========================================
    # Bölüm 1 – Kullanıcıdan Veri Alma
    # ==========================================
    n = int(input("Kaç sayı gireceksiniz: "))
    
    dizi = []
    for i in range(n):
        sayi = int(input(f"Sayı {i+1}: "))
        dizi.append(sayi)

    if n == 0:
        print("Hiç sayı girmediniz.")
        return

    # ==========================================
    # Bölüm 2 – Dizi Analizi
    # ==========================================
    toplam = 0
    en_buyuk = dizi[0] 
    en_kucuk = dizi[0] 

    for sayi in dizi:
        toplam += sayi 
        if sayi > en_buyuk:
            en_buyuk = sayi
        if sayi < en_kucuk:
            en_kucuk = sayi

    ortalama = toplam / n

    print("\n--- Bölüm 2 Sonuçları ---")
    print(f"Toplam: {toplam}")
    print(f"Ortalama: {ortalama}")
    print(f"En büyük sayı: {en_buyuk}")
    print(f"En küçük sayı: {en_kucuk}")

    # ==========================================
    # Bölüm 3 – Özel Analiz
    # ==========================================
    cift_sayi_adedi = 0
    tek_sayi_adedi = 0
    ondan_buyuk_adedi = 0

    for sayi in dizi:
        if sayi % 2 == 0:
            cift_sayi_adedi += 1
        else:
            tek_sayi_adedi += 1
            
        if sayi > 10:
            ondan_buyuk_adedi += 1

    print("\n--- Bölüm 3 Sonuçları ---")
    print(f"Çift sayı sayısı: {cift_sayi_adedi}")
    print(f"Tek sayı sayısı: {tek_sayi_adedi}")
    print(f"10'dan büyük sayı sayısı: {ondan_buyuk_adedi}")

    # ==========================================
    # Bölüm 4 – Diziyi Ters Yazdırma
    # ==========================================
    print("\n--- Bölüm 4 Sonuçları ---")
    print(f"Orijinal dizi: {dizi}\n")
    print("Ters dizi:")
    
    for i in range(n-1, -1, -1):
        print(dizi[i], end=" ")
    print()

    # ==========================================
    # Bölüm 5 – Sayı Arama
    # ==========================================
    print("\n--- Bölüm 5 Sonuçları ---")
    aranan_sayi = int(input("Aranacak sayı: "))
    
    bulundu_mu = False
    for sayi in dizi:
        if sayi == aranan_sayi:
            bulundu_mu = True
            break
            
    if bulundu_mu:
        print("\nSayı dizide bulundu")
    else:
        print("\nSayı dizide bulunamadı")

    # ==========================================
    # Bonus (İsteğe Bağlı)
    # ==========================================
    print("\n--- Bonus Özellikler ---")
    
    negatifler = []
    ortalamadan_buyukler = []
    frekanslar = {}
    
    for sayi in dizi:
        if sayi < 0:
            negatifler.append(sayi)
        if sayi > ortalama:
            ortalamadan_buyukler.append(sayi)
        frekanslar[sayi] = frekanslar.get(sayi, 0) + 1

    en_cok_tekrar_eden = None
    en_yuksek_frekans = 0
    for sayi, frekans in frekanslar.items():
        if frekans > en_yuksek_frekans:
            en_yuksek_frekans = frekans
            en_cok_tekrar_eden = sayi

    print(f"Negatif sayılar: {negatifler}")
    print(f"Ortalamanın üzerindeki sayılar: {ortalamadan_buyukler}")
    
    if en_yuksek_frekans == 1:
        print("Tüm sayılar sadece 1 kez tekrar etmiş.")
    else:
        print(f"En çok tekrar eden sayı: {en_cok_tekrar_eden} ({en_yuksek_frekans} kez)")

if __name__ == "__main__":
    main()