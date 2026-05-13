# ==============================================================================
# BÖLÜM 1 & 2 & 3 - Insertion Sort Fonksiyonu, Çıktılar ve Sayaçlar
# ==============================================================================
def insertion_sort(dizi):
    # Orijinal listeyi değiştirmemek için kopyası üzerinde çalışıyoruz
    kopya_dizi = dizi.copy() 
    karsilastirma_sayisi = 0
    yer_degistirme_sayisi = 0

    print(f"Başlangıç: {kopya_dizi}")

    # Eğer dizi boşsa veya 1 elemanlıysa zaten sıralıdır
    if len(kopya_dizi) <= 1:
        print(f"\nToplam karşılaştırma sayısı: {karsilastirma_sayisi}")
        print(f"Toplam yer değiştirme sayısı: {yer_degistirme_sayisi}")
        return kopya_dizi

    for i in range(1, len(kopya_dizi)):
        key = kopya_dizi[i]
        j = i - 1

        # Key elemanını sol taraftaki sıralı kısımla karşılaştırıp yerini buluyoruz
        while j >= 0:
            karsilastirma_sayisi += 1
            if kopya_dizi[j] > key:
                kopya_dizi[j + 1] = kopya_dizi[j] # Elemanı sağa kaydır
                yer_degistirme_sayisi += 1
                j -= 1
            else:
                break # Doğru konum bulundu, döngüden çık

        # Key elemanını bulduğumuz boşluğa yerleştiriyoruz 
        # (Eğer kendi yerinde kalmadıysa bu da bir yer değiştirmedir)
        if j + 1 != i:
            kopya_dizi[j + 1] = key
            yer_degistirme_sayisi += 1

        # Her dış döngü adımından sonra dizinin güncel halini yazdır (Bölüm 2)
        print(f"Adım {i}: {kopya_dizi}")

    print(f"\nToplam karşılaştırma sayısı: {karsilastirma_sayisi}")
    print(f"Toplam yer değiştirme sayısı: {yer_degistirme_sayisi}")
    return kopya_dizi


# ==============================================================================
# BÖLÜM 4 - Testler
# ==============================================================================
def testleri_calistir():
    test_dizileri = [
        [5, 3, 8, 1],
        [1, 2, 3, 4],
        [9, 7, 5, 3],
        [4],
        [],
        [5, 5, 5, 5],
        [10, -2, 3, -1],
        [100, 50, 25, 75]
    ]

    print("--- ZORUNLU TESTLER BAŞLIYOR ---\n")
    for index, dizi in enumerate(test_dizileri, 1):
        print(f"Test {index}: Dizi = {dizi}")
        insertion_sort(dizi)
        print("-" * 40)


# ==============================================================================
# BÖLÜM 5 - Kullanıcıdan Girdi Alma
# ==============================================================================
def kullanicidan_girdi_al():
    print("\n--- KULLANICI GİRDİSİ İLE SIRALAMA ---")
    try:
        adet_str = input("Kaç sayı gireceksiniz: ")
        if not adet_str.strip():
            return
            
        adet = int(adet_str)
        kullanici_dizisi = []
        for i in range(adet):
            sayi = int(input(f"Sayı {i+1}: "))
            kullanici_dizisi.append(sayi)

        print("\nSıralanıyor...\n")
        sirali_dizi = insertion_sort(kullanici_dizisi)
        print(f"\nSıralı hali: {sirali_dizi}")
        
    except ValueError:
        print("Lütfen geçerli bir tam sayı giriniz.")


# ==============================================================================
# BÖLÜM 6 - Zaman Karmaşıklığı Analizi (Time Complexity)
# ==============================================================================
# 1. Insertion Sort'un zaman karmaşıklığı nedir?
#    - Ortalama (Average Case) Zaman Karmaşıklığı: O(n^2)
#
# 2. En iyi durum nedir?
#    - En İyi Durum (Best Case): O(n). Dizi zaten küçükten büyüğe sıralıysa,
#      içteki while döngüsü hiç çalışmaz (koşul sağlanmaz), sadece dıştaki for 
#      döngüsü n kere döner ve işlem çok hızlı biter.
#
# 3. En kötü durum nedir?
#    - En Kötü Durum (Worst Case): O(n^2). Dizi tam tersi sıralıysa (büyükten küçüğe),
#      döngüdeki her eleman dizinin en başına kadar taşınmak zorunda kalır. İç içe
#      döngüler maksimum sayıda çalışır.
#
# 4. Zaten sıralı bir dizide nasıl davranır?
#    - Algoritma çok verimli çalışır. İç döngüdeki koşul (kopya_dizi[j] > key) 
#      hiçbir zaman sağlanmayacağı için elemanlar yer değiştirmez. Algoritma 
#      diziyi sadece bir kez tarar ve süreci O(n) sürede tamamlar.
# ==============================================================================


if __name__ == "__main__":
    # Önce hocanın istediği 8 testi çalıştırıyoruz
    testleri_calistir()
    
    # Ardından programın sonunda kullanıcıdan girdi alıyoruz
    kullanicidan_girdi_al()