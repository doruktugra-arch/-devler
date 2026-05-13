class TekYonBagLis:
    data = None
    conn = None

def ListGezme(gezici):
    print(gezici.data)
    if gezici.conn != None:
        ListGezme(gezici.conn)
    else:
        return "LİSTE BİTTİ"

def ListeEkleme(veri,tail):
    yeni = TekYonBagLis()
    yeni.data = veri
    tail.conn = yeni
    return yeni

ilkeleman = TekYonBagLis()
ilkeleman.data = "İsmail"

ikincieleman = TekYonBagLis()
ikincieleman.data = "Tuğra"

head = ilkeleman
tail = ikincieleman

ilkeleman.conn = ikincieleman

ListGezme(head)

tail = ListeEkleme("Osimhen", tail)
ListGezme(head)

tail = ListeEkleme("Icardi", tail)
ListGezme(head)

tail = ListeEkleme("Doruk", tail)
ListGezme(head)

tail.conn = head
#ListGezme(head)

def RingListGezme(head, gecici):
    print(gecici.data)
    if gecici.conn != head:
        RingListGezme(head,gecici.conn)
    else:
        return "LİSTE BİTTİ"
    
RingListGezme(head,head)



def TekYonluSil(head, veri):
    # 1. Durum: Liste boşsa
    if head is None:
        print("Liste boş, silinecek veri yok.")
        return None

    # 2. Durum: Silinmek istenen veri en baştaysa
    if head.data == veri:
        print(f"'{veri}' baştan silindi.")
        return head.conn # Yeni baş düğümü döndürür

    # 3. Durum: Ortadan veya sondan silme için arama yap
    gecici = head
    while gecici.conn is not None and gecici.conn.data != veri:
        gecici = gecici.conn

    # Veri bulunamadıysa
    if gecici.conn is None:
        print(f"'{veri}' listede bulunamadı.")
    else:
        # Veri bulundu, aradaki bağlantıyı kopararak silme işlemini gerçekleştir
        print(f"'{veri}' listeden silindi.")
        gecici.conn = gecici.conn.conn
    return head



def RingListSil(head, veri):
    if head is None:
        print("Ring liste boş.")
        return None

    # Listede sadece 1 eleman varsa ve o siliniyorsa
    if head.data == veri and head.conn == head:
        print(f"'{veri}' silindi. Liste boşaldı.")
        return None

    # Silinecek veri en baştaysa
    if head.data == veri:
        tail = head
        # En son elemanı bul
        while tail.conn != head:
            tail = tail.conn
        
        yeni_head = head.conn
        tail.conn = yeni_head # Son elemanı yeni başa bağla
        print(f"'{veri}' baş düğümden silindi.")
        return yeni_head

    # Ortadan veya sondan silme
    gecici = head
    while gecici.conn != head and gecici.conn.data != veri:
        gecici = gecici.conn

    if gecici.conn == head:
        print(f"'{veri}' bulunamadı.")
    else:
        print(f"'{veri}' silindi.")
        gecici.conn = gecici.conn.conn
        
    return head



class CiftYonBagLis:
    data = None
    next = None
    prev = None

def CiftYonluEkle(tail, veri):
    yeni = CiftYonBagLis()
    yeni.data = veri
    
    # Liste tamamen boşsa ilk eleman ekleniyor demektir
    if tail is None:
        print(f"'{veri}' ilk eleman olarak eklendi.")
        return yeni, yeni # Döndürülen değerler: head ve tail
    
    # Sona eleman ekleme işlemi
    tail.next = yeni
    yeni.prev = tail
    print(f"'{veri}' sona eklendi.")
    
    return yeni # Yeni tail (kuyruk) güncellenmiş oldu



def CiftYonluSil(head, veri):
    if head is None:
        print("Çift yönlü liste boş.")
        return None

    gecici = head

    # Silinecek veriyi bulana kadar ilerle
    while gecici is not None and gecici.data != veri:
        gecici = gecici.next

    # Veri listede yoksa
    if gecici is None:
        print(f"'{veri}' bulunamadı.")
        return head

    # 1. Durum: Silinecek eleman en baştaysa
    if gecici == head:
        yeni_head = head.next
        if yeni_head is not None:
            yeni_head.prev = None
        print(f"'{veri}' baştan silindi.")
        return yeni_head

    # 2. ve 3. Durum: Silinecek eleman ortada veya sondayken
    if gecici.next is not None: # Eğer sonda değilse (ortadaysa)
        gecici.next.prev = gecici.prev
    
    gecici.prev.next = gecici.next
    print(f"'{veri}' silindi.")
    
    return head



def CiftYonluIleriGez(gezici):
    if gezici is None:
        print("İLERİ GEZME BİTTİ\n")
        return
    
    print(gezici.data)
    CiftYonluIleriGez(gezici.next) # Bir sonrakine geç


def CiftYonluGeriGez(gezici):
    if gezici is None:
        print("GERİ GEZME BİTTİ\n")
        return
    
    print(gezici.data)
    CiftYonluGeriGez(gezici.prev) # Bir öncekine geç