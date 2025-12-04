# main.py

import random
import os
# kuantum_nesneleri.py dosyasından tüm sınıfları içe aktarıyoruz
from kuantum_nesneleri import (
    VeriPaketi, KaranlikMadde, 
    AntiMadde, IKritik, KuantumCokusuException
)

envanter = []

def goster_menuyu():
   #
   
    os.system('cls' if os.name == 'nt' else 'clear') # Konsolu temizle
    print("=" * 30)
    print("KUANTUM AMBARI KONTROL PANELİ")
    print("=" * 30)
    print(f"Toplam Nesne: {len(envanter)}")
    print("1. Yeni Nesne Ekle (Rastgele)")
    print("2. Tüm Envanteri Listele (Durum Raporu)")
    print("3. Nesneyi Analiz Et (ID isteyerek)")
    print("4. Acil Durum Soğutması Yap (Sadece IKritik olanlar için!)")
    print("5. Çıkış")
    print("-" * 30)
    secim = input("Seçiminiz: ")
    return secim

def yeni_nesne_ekle():
    tip = random.randint(1, 3) 
    
    if tip == 1:
        yeni_nesne = VeriPaketi()
    elif tip == 2:
        yeni_nesne = KaranlikMadde()
    else:
        yeni_nesne = AntiMadde()
        
    envanter.append(yeni_nesne)
    print(f"\n*** Yeni Nesne Eklendi! Tipi: {yeni_nesne.__class__.__name__} - ID: {yeni_nesne.id} ***")

def tum_envanteri_listele():
    if not envanter:
        print("\nEnvanterde hiç nesne bulunmamaktadır.")
        return

    print("\n--- ENVANTER DURUM RAPORU ---")
    for nesne in envanter:
        print(nesne.durum_bilgisi())

def nesne_bul(nesne_id):
    for nesne in envanter:
        if nesne.id.upper() == nesne_id.upper():
            return nesne
    print(f"HATA: '{nesne_id}' ID'li nesne envanterde bulunamadı.")
    return None

def nesneyi_analiz_et():
    nesne_id = input("Analiz edilecek nesnenin ID'sini girin: ")
    nesne = nesne_bul(nesne_id)

    if nesne:
        nesne.analiz_et()
        
        # Kritik Kontrol: Hata Fırlatma
        if nesne.stabilite <= 0:
            raise KuantumCokusuException(nesne.id)

def acil_durum_sogutmasi_yap():
    nesne_id = input("Soğutulacak kritik nesnenin ID'sini girin: ")
    nesne = nesne_bul(nesne_id)

    if nesne:
        # Tip Kontrolü: Nesnenin IKritik arayüzünü uygulayıp uygulamadığını kontrol et.
        # Python'da isinstance kullanılır.
        if isinstance(nesne, IKritik):
            nesne.acil_durum_sogutmasi()
        else:
            print(f"\n\033[91mHATA: {nesne.id} ID'li nesne kritik değildir! Bu nesne soğutulamaz!\033[0m")

# ----------------------------------------------------
# MAIN LOOP
# ----------------------------------------------------
if __name__ == "__main__":
    try:
        while True:
            secim = goster_menuyu()
            
            try:
                if secim == '1':
                    yeni_nesne_ekle()
                elif secim == '2':
                    tum_envanteri_listele()
                elif secim == '3':
                    nesneyi_analiz_et()
                elif secim == '4':
                    acil_durum_sogutmasi_yap()
                elif secim == '5':
                    print("Çıkış yapılıyor... Ambar kapatıldı.")
                    break
                else:
                    print("\nGeçersiz seçim. Lütfen 1-5 arası bir sayı girin.")
            except KuantumCokusuException as e:
                # Hata yakalandığında dıştaki bloğa gönderip programı sonlandırıyoruz.
                raise e 

            print("\n--- İşlem Tamamlandı. Devam etmek için Enter'a basın. ---")
            input() 

    except KuantumCokusuException as e:
        # Oyunun sonlanma anı
        print("\n" + "*" * 50)
        print("\033[41m\033[37m" + "SİSTEM ÇÖKTÜ! TAHLİYE BAŞLATILIYOR...".center(50) + "\033[0m")
        print("*" * 50)
        print(f"HATA DETAYI: {e}")
        print("Program Sonlandırıldı.")