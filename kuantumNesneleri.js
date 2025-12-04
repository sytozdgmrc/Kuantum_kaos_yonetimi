// kuantumNesneleri.js

class KuantumCokusuException extends Error {
    constructor(nesneId) {
        super(`Kuantum Çöküşü Gerçekleşti! Patlayan Nesne ID: ${nesneId}`);
        this.name = 'KuantumCokusuException';
        this.id = nesneId;
    }
}

class KuantumNesnesi {
    #stabilite = 0; // Kapsülleme için Private Class Field

    constructor(tehlikeSeviyesi, baslangicStabilite) {
        if (new.target === KuantumNesnesi) {
            throw new Error("KuantumNesnesi soyut bir sınıftır ve doğrudan örneklenemez.");
        }

        this.id = Math.random().toString(36).substring(2, 10).toUpperCase(); 
        this.tehlikeSeviyesi = tehlikeSeviyesi;
        this.stabilite = baslangicStabilite + Math.random() * 5; // Hafif rastgelelik
    }

    set stabilite(value) {
        if (value > 100) {
            this.#stabilite = 100;
        } else if (value < 0) {
            this.#stabilite = 0; 
        } else {
            this.#stabilite = value;
        }
    }

    get stabilite() {
        return this.#stabilite;
    }

    analizEt() {
        throw new Error("AnalizEt metodu alt sınıflarda uygulanmalıdır.");
    }

    durumBilgisi() {
        return `[${this.id}] - Stabilite: ${this.stabilite.toFixed(2)}% (Tehlike: ${this.tehlikeSeviyesi})`;
    }
}

class VeriPaketi extends KuantumNesnesi {
    constructor() { super(1, 85); }
    analizEt() {
        this.stabilite -= 5;
        console.log(`[ANALİZ] ${this.id} Veri içeriği okundu. Stabilite -5. Yeni Stabilite: ${this.stabilite.toFixed(2)}%`);
    }
}

class KaranlikMadde extends KuantumNesnesi {
    constructor() { super(7, 60); }
    analizEt() {
        this.stabilite -= 15;
        console.log(`[ANALİZ] ${this.id} Karanlık Madde enerji kaybetti. Stabilite -15. Yeni Stabilite: ${this.stabilite.toFixed(2)}%`);
    }
    acilDurumSogutmasi() { // IKritik simülasyonu
        this.stabilite += 50;
        console.log(`[KRİTİK BAŞARILI] ${this.id} Karanlık Madde Stabilize Edildi. Stabilite +50. Yeni Stabilite: ${this.stabilite.toFixed(2)}%`);
    }
}

class AntiMadde extends KuantumNesnesi {
    constructor() { super(10, 40); }
    analizEt() {
        this.stabilite -= 25;
        console.log('\x1b[33m%s\x1b[0m', "[!!! UYARI !!!] Evrenin dokusu titriyor..."); 
        console.log(`[ANALİZ] ${this.id} Anti Madde analiz edildi. Stabilite -25. Yeni Stabilite: ${this.stabilite.toFixed(2)}%`);
    }
    acilDurumSogutmasi() { // IKritik simülasyonu
        this.stabilite += 50;
        console.log(`[KRİTİK BAŞARILI] ${this.id} Anti Madde Soğutuldu. Stabilite +50. Yeni Stabilite: ${this.stabilite.toFixed(2)}%`);
    }
}

module.exports = {
    KuantumNesnesi, VeriPaketi, KaranlikMadde, 
    AntiMadde, KuantumCokusuException
};