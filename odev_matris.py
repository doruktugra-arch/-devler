# Dosya adı: odev_matris.py

def main():
    # Bölüm 1 – Matris Oluşturma
    # Kullanıcıdan matris boyutunu (n) alıyoruz.
    n = int(input("Matris boyutu (n): "))
    
    matris = []
    print("Elemanları girin (Her satırdaki elemanları boşluk bırakarak yazın):")
    for i in range(n):
        # Kullanıcının boşlukla ayırarak girdiği sayıları listeye çevirip matrise ekliyoruz.
        satir = list(map(int, input().split()))
        matris.append(satir)
        
    # Bölüm 2 – Matrisi Yazdırma
    print("\nMatris:\n")
    for satir in matris:
        for eleman in satir:
            print(eleman, end=" ")
        print()
        
    # Bölüm 3 – Matris Toplamı
    toplam = 0
    for satir in matris:
        for eleman in satir:
            toplam += eleman
    print(f"\nMatris toplamı: {toplam}")
    
    # Bölüm 4 – Köşegen Elemanları
    print("\nAna köşegen:\n")
    for i in range(n):
        print(matris[i][i])
        
    # Bölüm 5 – En Büyük Eleman
    en_buyuk = matris[0][0]
    for satir in matris:
        for eleman in satir:
            if eleman > en_buyuk:
                en_buyuk = eleman
    print(f"\nMatrisin en büyük sayısı: {en_buyuk}")
    
    # Bölüm 6 – Satır Toplamları
    print() # Çıktı formatını düzenlemek için boş bir satır
    for i in range(n):
        satir_toplami = 0
        for eleman in matris[i]:
            satir_toplami += eleman
        print(f"{i+1}. satır toplamı: {satir_toplami}")
        
    # ==========================================
    # BONUS (İSTEĞE BAĞLI) BÖLÜMÜ
    # ==========================================
    print("\n--- Bonus Özellikler ---")
    
    # 1. Matrisin en küçük sayısını bulma
    en_kucuk = matris[0][0]
    for satir in matris:
        for eleman in satir:
            if eleman < en_kucuk:
                en_kucuk = eleman
    print(f"Matrisin en küçük sayısı: {en_kucuk}")
    
    # 2. Sütun toplamlarını hesaplama
    print()
    for j in range(n):
        sutun_toplami = 0
        for i in range(n):
            sutun_toplami += matris[i][j]
        print(f"{j+1}. sütun toplamı: {sutun_toplami}")
        
    # 3. Matrisi ters yazdırma
    print("\nTers yazdırılmış matris:\n")
    for i in range(n-1, -1, -1):
        for j in range(n-1, -1, -1):
            print(matris[i][j], end=" ")
        print()
        
    # 4. Çift sayıları listeleme
    cift_sayilar = []
    for satir in matris:
        for eleman in satir:
            if eleman % 2 == 0:
                cift_sayilar.append(eleman)
    print(f"\nÇift sayılar: {cift_sayilar}")

# Programın doğrudan çalıştırıldığını kontrol eden yapı
if __name__ == "__main__":
    main()