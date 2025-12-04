// main.js

const {
    VeriPaketi, KaranlikMadde, AntiMadde, KuantumCokusuException
} = require('./kuantumNesneleri');

const readline = require('readline');
const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

let envanter = []; 

function gosterMenuyu() {
    console.clear(); 
    console.log("================================");
    console.log("KUANTUM AMBARI KONTROL PANELİ");
    console.log("================================");
    console.log(`Toplam Nesne: ${envanter.length}`);
    console.log("1. Yeni Nesne Ekle (Rastgele)");
    console.log("2. Tüm Envanteri Listele (Durum Raporu)");
    console.log("3. Nesneyi Analiz Et (ID isteyerek)");
    console.log("4. Acil Durum Soğutması Yap (Sadece IKritik olanlar için!)");
    console.log("5. Çıkış");
    console.log("--------------------------------");
}

function yeniNesneEkle() {
    const tip = Math.floor(Math.random() * 3);
    let yeniNesne;

    if (tip === 0) {
        yeniNesne = new VeriPaketi();
    } else if (tip === 1) {
        yeniNesne = new KaranlikMadde();
    } else {
        yeniNesne = new AntiMadde();
    }

    envanter.push(yeniNesne);
    console.log(`\n*** Yeni Nesne Eklendi! Tipi: ${yeniNesne.constructor.name} - ID: ${yeniNesne.id} ***`);
}

function tumEnvanteriListele() {
    if (envanter.length === 0) {
        console.log("\nEnvanterde hiç nesne bulunmamaktadır.");
        return;
    }
    console.log("\n--- ENVANTER DURUM RAPORU ---");
    envanter.forEach(nesne => {
        console.log(nesne.durumBilgisi());
    });
}

function nesneBul(id) {
    const nesne = envanter.find(n => n.id.toUpperCase() === id.toUpperCase());
    if (!nesne) {
        console.log(`HATA: '${id}' ID'li nesne envanterde bulunamadı.`);
    }
    return nesne;
}

function nesneyiAnalizEt(id) {
    const nesne = nesneBul(id);
    if (nesne) {
        nesne.analizEt(); 
        if (nesne.stabilite <= 0) {
            throw new KuantumCokusuException(nesne.id); 
        }
    }
}

function acilDurumSogutmasiYap(id) {
    const nesne = nesneBul(id);
    if (nesne) {
        // Duck Typing: acilDurumSogutmasi metoduna sahip mi?
        if (typeof nesne.acilDurumSogutmasi === 'function') {
            nesne.acilDurumSogutmasi();
        } else {
            console.log('\x1b[31m%s\x1b[0m', `\nHATA: ${nesne.id} ID'li nesne kritik değildir! Bu nesne soğutulamaz!`);
        }
    }
}

function bekleVeDevamEt() {
    rl.question('\n--- İşlem Tamamlandı. Devam etmek için ENTER tuşuna basın. ---', () => {
        mainLoop(); 
    });
}

function mainLoop() {
    gosterMenuyu();
    
    rl.question('Seçiminiz: ', (secim) => {
        const inputID = (callback) => {
            rl.question('Nesnenin ID\'sini girin: ', (id) => {
                try {
                    callback(id);
                } catch (error) {
                    handleError(error);
                    return;
                }
                bekleVeDevamEt();
            });
        };

        try {
            switch (secim.trim()) {
                case '1': yeniNesneEkle(); bekleVeDevamEt(); break;
                case '2': tumEnvanteriListele(); break;
                case '3': inputID(nesneyiAnalizEt); return;
                case '4': inputID(acilDurumSogutmasiYap); return;
                case '5': console.log("Çıkış yapılıyor... Ambar kapatıldı."); rl.close(); return;
                default: console.log("\nGeçersiz seçim. Lütfen 1-5 arası bir sayı girin."); bekleVeDevamEt(); break;
            }
        } catch (error) {
            handleError(error);
        }
    });
}

function handleError(error) {
    if (error instanceof KuantumCokusuException) {
        console.clear();
        console.log("\n" + "*".repeat(50));
        console.log('\x1b[41m\x1b[37m%s\x1b[0m', "SİSTEM ÇÖKTÜ! TAHLİYE BAŞLATILIYOR...".padEnd(50, ' '));
        console.log("*".repeat(50));
        console.log(`\nHATA DETAYI: ${error.message}`);
        rl.close();
    } else {
        console.error("Beklenmeyen bir hata oluştu:", error.message);
        bekleVeDevamEt();
    }
}

// Uygulamayı başlat
mainLoop();