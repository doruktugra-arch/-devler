class TekYonBagLis:
    data = None
    conn = None

def ListGezme(gezici):
    if gezici is None:
        return
    print(gezici.data)
    if gezici.conn != None:
        ListGezme(gezici.conn)
    else:
        print("LİSTE BİTTİ\n")

def ListeEkleme(veri, tail):
    yeni = TekYonBagLis()
    yeni.data = veri
    tail.conn = yeni
    return yeni

def RingListGezme(head, gecici):
    if gecici is None:
        return
    print(gecici.data)
    if gecici.conn != head:
        RingListGezme(head, gecici.conn)
    else:
        print("RİNG LİSTE BİTTİ\n")

def TekYonluSil(head, veri):
    # Liste boşsa
    if head is None:
        print("Hata: Liste boş, silinecek veri yok.")
        return None

    if head.data == veri:
        print(f"Tek Yönlü Liste: '{veri}' baştan silindi.")
        return head.conn

    gecici = head
    while gecici.conn is not None and gecici.conn.data != veri:
        gecici = gecici.conn

    if gecici.conn is None:
        print(f"Tek Yönlü Liste: '{veri}' listede bulunamadı.")
        return head
    else:
        print(f"Tek Yönlü Liste: '{veri}' listeden silindi.")
        gecici.conn = gecici.conn.conn
        return head

def RingListSil(head, veri):
    if head is None:
        print("Hata: Ring liste boş.")
        return None

    if head.data == veri and head.conn == head:
        print(f"Ring Liste: '{veri}' silindi. Liste tamamen boşaldı.")
        return None

    if head.data == veri:
        tail = head
        while tail.conn != head:
            tail = tail.conn
        
        yeni_head = head.conn
        tail.conn = yeni_head
        print(f"Ring Liste: '{veri}' (baş düğüm) silindi.")
        return yeni_head

    gecici = head
    while gecici.conn != head and gecici.conn.data != veri:
        gecici = gecici.conn

    if gecici.conn == head:
        print(f"Ring Liste: '{veri}' bulunamadı.")
        return head
    else:
        print(f"Ring Liste: '{veri}' silindi.")
        gecici.conn = gecici.conn.conn
        return head

class CiftYonBagLis:
    data = None
    next = None
    prev = None

def CiftYonluEkle(tail, veri):
    yeni = CiftYonBagLis()
    yeni.data = veri
    
    if tail is None:
        print(f"Çift Yönlü Liste: '{veri}' ilk eleman olarak eklendi.")
        return yeni, yeni
    
    tail.next = yeni
    yeni.prev = tail
    print(f"Çift Yönlü Liste: '{veri}' sona eklendi.")
    return yeni

def CiftYonluSil(head, veri):
    if head is None:
        print("Hata: Çift yönlü liste boş.")
        return None

    gecici = head

    while gecici is not None and gecici.data != veri:
        gecici = gecici.next

    if gecici is None:
        print(f"Çift Yönlü Liste: '{veri}' bulunamadı.")
        return head

    if gecici == head:
        yeni_head = head.next
        if yeni_head is not None:
            yeni_head.prev = None
        print(f"Çift Yönlü Liste: '{veri}' baştan silindi.")
        return yeni_head

    if gecici.next is not None:
        gecici.next.prev = gecici.prev
    
    gecici.prev.next = gecici.next
    print(f"Çift Yönlü Liste: '{veri}' silindi.")
    
    return head

def CiftYonluIleriGez(gezici):
    if gezici is None:
        print("İLERİ GEZME BİTTİ\n")
        return
    print(gezici.data)
    CiftYonluIleriGez(gezici.next)

def CiftYonluGeriGez(gezici):
    if gezici is None:
        print("GERİ GEZME BİTTİ\n")
        return
    print(gezici.data)
    CiftYonluGeriGez(gezici.prev)

if __name__ == "__main__":
    print("--- TEK YÖNLÜ LİSTE TESTLERİ ---")
    ilkeleman = TekYonBagLis()
    ilkeleman.data = "İsmail"
    ikincieleman = TekYonBagLis()
    ikincieleman.data = "Tuğra"
    
    head_tek = ilkeleman
    tail_tek = ikincieleman
    ilkeleman.conn = ikincieleman
    
    tail_tek = ListeEkleme("Osimhen", tail_tek)
    tail_tek = ListeEkleme("Icardi", tail_tek)
    tail_tek = ListeEkleme("Doruk", tail_tek)
    
    print("Silme Öncesi Tek Yönlü Liste:")
    ListGezme(head_tek)
    
    head_tek = TekYonluSil(head_tek, "Osimhen")
    head_tek = TekYonluSil(head_tek, "İsmail")
    head_tek = TekYonluSil(head_tek, "Ronaldo")
    
    print("\nSilme Sonrası Tek Yönlü Liste:")
    ListGezme(head_tek)

    print("--- RİNG LİSTE TESTLERİ ---")
  
    tail_tek.conn = head_tek
    
    head_tek = RingListSil(head_tek, "Tuğra")
    head_tek = RingListSil(head_tek, "Doruk")
    
    print("\nSilme Sonrası Ring Liste:")
    RingListGezme(head_tek, head_tek)

    print("--- ÇİFT YÖNLÜ LİSTE TESTLERİ ---")
    head_cift, tail_cift = CiftYonluEkle(None, "Elma")
    tail_cift = CiftYonluEkle(tail_cift, "Armut")
    tail_cift = CiftYonluEkle(tail_cift, "Muz")
    tail_cift = CiftYonluEkle(tail_cift, "Kiraz")
    
    print("\nEkleme Sonrası İleri Gezme:")
    CiftYonluIleriGez(head_cift)
    
    print("Ekleme Sonrası Geri Gezme:")
    CiftYonluGeriGez(tail_cift)
    
    head_cift = CiftYonluSil(head_cift, "Elma")
    head_cift = CiftYonluSil(head_cift, "Muz")
    head_cift = CiftYonluSil(head_cift, "Çilek")
    
    print("\nSilme İşlemlerinden Sonra İleri Gezme:")
    CiftYonluIleriGez(head_cift)