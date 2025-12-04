# kuantum_nesneleri.py

from abc import ABC, abstractmethod
import uuid # Rastgele ID için
import random # Stabiliteye rastgelelik katmak için

# ----------------------------------------------------
# 1. TEMEL YAPI: KuantumNesnesi (Abstract Class & Encapsulation)
# ----------------------------------------------------

class KuantumNesnesi(ABC):
    """Tüm kuantum nesnelerinin atası olan soyut sınıf."""
    
    def __init__(self, tehlike_seviyesi, baslangic_stabilite_min):
        # Kapsüllenmiş alan
        self._stabilite = 0 
        # ID, tehlike seviyesi ve başlangıç stabilitesi ayarlanır
        self.id = uuid.uuid4().hex[:8].upper()
        self.tehlike_seviyesi = tehlike_seviyesi
        
        # Başlangıç stabilitesine hafif rastgelelik ekleyelim
        baslangic_stabilite = baslangic_stabilite_min + random.random() * 5
        self.stabilite = baslangic_stabilite 

    @property
    def stabilite(self):
        """Getter: Stabilite değerini döndürür."""
        return self._stabilite

    @stabilite.setter
    def stabilite(self, value):
        """Setter: Stabiliteyi 0-100 aralığında zorunlu kılar (Encapsulation)."""
        if value > 100:
            self._stabilite = 100
        elif value < 0:
            self._stabilite = 0 # Çöküş kontrolü main loop'ta yapılacak
        else:
            self._stabilite = value

    @abstractmethod
    def analiz_et(self):
        """Soyut metot, alt sınıflar uygulamak zorunda."""
        pass

    def durum_bilgisi(self):
        """ID ve stabilite bilgisini döndürür."""
        return f"[{self.id}] - Stabilite: {self.stabilite:.2f}% (Tehlike: {self.tehlike_seviyesi})"

# ----------------------------------------------------
# 2. ARAYÜZ: IKritik (Abstract Base Class - ABC)
# ----------------------------------------------------

class IKritik(ABC):
    """Sadece tehlikeli nesneler için arayüz."""

    @abstractmethod
    def acil_durum_sogutmasi(self):
        """Kritik soğutma metodu, alt sınıflar uygulamak zorunda."""
        pass

# ----------------------------------------------------
# 3. ÖZEL HATA YÖNETİMİ: KuantumCokusuException
# ----------------------------------------------------

class KuantumCokusuException(Exception):
    """Stabilitenin 0 veya altına düştüğünde fırlatılacak özel hata."""
    def __init__(self, nesne_id):
        super().__init__(f"Kuantum Çöküşü Gerçekleşti! Patlayan Nesne ID: {nesne_id}")

# ----------------------------------------------------
# 4. NESNE ÇEŞİTLERİ (Inheritance & Polymorphism)
# ----------------------------------------------------

class VeriPaketi(KuantumNesnesi):
    def __init__(self):
        super().__init__(tehlike_seviyesi=1, baslangic_stabilite_min=80)

    def analiz_et(self):
        self.stabilite -= 5 
        print(f"[ANALİZ] {self.id} Veri içeriği okundu. Stabilite -5. Yeni Stabilite: {self.stabilite:.2f}%")

class KaranlikMadde(KuantumNesnesi, IKritik):
    def __init__(self):
        super().__init__(tehlike_seviyesi=7, baslangic_stabilite_min=55)

    def analiz_et(self):
        self.stabilite -= 15
        print(f"[ANALİZ] {self.id} Karanlık Madde enerji kaybetti. Stabilite -15. Yeni Stabilite: {self.stabilite:.2f}%")

    def acil_durum_sogutmasi(self):
        self.stabilite += 50
        print(f"[KRİTİK BAŞARILI] {self.id} Karanlık Madde Stabilize Edildi. Stabilite +50. Yeni Stabilite: {self.stabilite:.2f}%")

class AntiMadde(KuantumNesnesi, IKritik):
    def __init__(self):
        super().__init__(tehlike_seviyesi=10, baslangic_stabilite_min=35)

    def analiz_et(self):
        self.stabilite -= 25
        print("\033[93m[!!! UYARI !!!] Evrenin dokusu titriyor...\033[0m") 
        print(f"[ANALİZ] {self.id} Anti Madde analiz edildi. Stabilite -25. Yeni Stabilite: {self.stabilite:.2f}%")

    def acil_durum_sogutmasi(self):
        self.stabilite += 50
        print(f"[KRİTİK BAŞARILI] {self.id} Anti Madde Soğutuldu. Stabilite +50. Yeni Stabilite: {self.stabilite:.2f}%")