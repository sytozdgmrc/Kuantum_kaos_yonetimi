import java.util.ArrayList;
import java.util.List;
import java.util.Random;
import java.util.Scanner;

// Kuantum Cokusu Exception
class KuantumCokusuException extends Exception {
    public KuantumCokusuException(String nesneId) {
        super("Nesne patladi: " + nesneId);
    }
}

// IKritik interface
interface IKritik {
    void AcilDurumSogutmasi();
}

// Soyut sinif KuantumNesnesi
abstract class KuantumNesnesi {
    private String id;
    private double stabilite; // 0 - 100
    private int tehlikeSeviyesi; // 1 - 10

    public KuantumNesnesi(String id, double stabilite, int tehlikeSeviyesi) {
        this.id = id;
        setStabilite(stabilite);
        setTehlikeSeviyesi(tehlikeSeviyesi);
    }

    public String getId() {
        return id;
    }

    public double getStabilite() {
        return stabilite;
    }

    // Kapsulleme: 0-100 araliginda tut
    protected void setStabilite(double stabilite) {
        if (stabilite > 100) {
            this.stabilite = 100;
        } else if (stabilite < 0) {
            this.stabilite = 0;
        } else {
            this.stabilite = stabilite;
        }
    }

    public int getTehlikeSeviyesi() {
        return tehlikeSeviyesi;
    }

    private void setTehlikeSeviyesi(int sev) {
        if (sev < 1) sev = 1;
        if (sev > 10) sev = 10;
        this.tehlikeSeviyesi = sev;
    }

    // Soyut metot
    public abstract void AnalizEt() throws KuantumCokusuException;

    public String DurumBilgisi() {
        return String.format("ID: %s | Stabilite: %.1f%% | Tehlike: %d", id, stabilite, tehlikeSeviyesi);
    }

    // Alt siniflarin stabiliteyi azaltmasi icin yardımcı
    protected void azaltStabilite(double miktar) throws KuantumCokusuException {
        setStabilite(this.stabilite - miktar);
        if (this.stabilite <= 0) {
            throw new KuantumCokusuException(this.id);
        }
    }

    // Alt siniflarin acil sogutma ile stabilite artirmasi icin
    protected void artirStabilite(double miktar) {
        setStabilite(this.stabilite + miktar);
    }
}

// VeriPaketi - guvenli
class VeriPaketi extends KuantumNesnesi {
    public VeriPaketi(String id) {
        super(id, 100.0, 1);
    }

    @Override
    public void AnalizEt() throws KuantumCokusuException {
        // Stabilite sadece 5 birim dusur
        System.out.println("Veri iceriği okundu.");
        azaltStabilite(5);
    }
}

// KaranlikMadde - IKritik uygular
class KaranlikMadde extends KuantumNesnesi implements IKritik {
    public KaranlikMadde(String id) {
        super(id, 80.0, 7);
    }

    @Override
    public void AnalizEt() throws KuantumCokusuException {
        System.out.println("Karanlik madde analiz ediliyor...");
        azaltStabilite(15);
    }

    @Override
    public void AcilDurumSogutmasi() {
        System.out.println("Karanlik madde icin acil sogutma uygulandi.");
        artirStabilite(50);
    }
}

// AntiMadde - en tehlikeli
class AntiMadde extends KuantumNesnesi implements IKritik {
    public AntiMadde(String id) {
        super(id, 70.0, 10);
    }

    @Override
    public void AnalizEt() throws KuantumCokusuException {
        System.out.println("Evrenin dokusu titriyor...");
        azaltStabilite(25);
    }

    @Override
    public void AcilDurumSogutmasi() {
        System.out.println("AntiMadde icin acil sogutma uygulandi.");
        artirStabilite(50);
    }
}

// Main sinifi
public class Main {
    private static List<KuantumNesnesi> envanter = new ArrayList<>();
    private static Scanner scanner = new Scanner(System.in);
    private static Random random = new Random();

    public static void main(String[] args) {
        while (true) {
            try {
                gosterMenuyu();
                int secim = okuInt("Seciminiz: ");
                switch (secim) {
                    case 1:
                        yeniNesneEkle();
                        break;
                    case 2:
                        tumEnvanteriListele();
                        break;
                    case 3:
                        nesneyiAnalizEt();
                        break;
                    case 4:
                        acilDurumSogutmasiYap();
                        break;
                    case 5:
                        System.out.println("Cikis yapiliyor. Iyi gunler.");
                        System.exit(0);
                        break;
                    default:
                        System.out.println("Gecersiz secim. Tekrar deneyin.");
                }
            } catch (KuantumCokusuException ex) {
                // Game Over
                System.out.println();
                System.out.println("SISTEM COKTU! TAHLIYE BASLATILIYOR...");
                System.out.println("Patlayan nesne: " + ex.getMessage());
                System.exit(1);
            } catch (Exception ex) {
                System.out.println("Beklenmeyen hata: " + ex.getMessage());
            }
        }
    }

    private static void gosterMenuyu() {
        System.out.println();
        System.out.println("==============================");
        System.out.println("KUANTUM AMBARI KONTROL PANELI");
        System.out.println("==============================");
        System.out.println("Toplam Nesne: " + envanter.size());
        System.out.println("1. Yeni Nesne Ekle (Rastgele)");
        System.out.println("2. Tum Envanteri Listele (Durum Raporu)");
        System.out.println("3. Nesneyi Analiz Et (ID ile)");
        System.out.println("4. Acil Durum Sogutmasi Yap (Sadece IKritik olanlar)");
        System.out.println("5. Cikis");
    }

    private static int okuInt(String prompt) {
        System.out.print(prompt);
        while (!scanner.hasNextInt()) {
            System.out.print("Lutfen bir sayi girin: ");
            scanner.next();
        }
        int val = scanner.nextInt();
        scanner.nextLine();
        return val;
    }

    private static String okuString(String prompt) {
        System.out.print(prompt);
        return scanner.nextLine().trim();
    }

    private static void yeniNesneEkle() {
        int tip = random.nextInt(3); // 0,1,2
        String id = olusturId();
        KuantumNesnesi nesne;
        switch (tip) {
            case 0:
                nesne = new VeriPaketi(id);
                System.out.println("Yeni VeriPaketi eklendi. ID: " + id);
                break;
            case 1:
                nesne = new KaranlikMadde(id);
                System.out.println("Yeni KaranlikMadde eklendi. ID: " + id);
                break;
            default:
                nesne = new AntiMadde(id);
                System.out.println("Yeni AntiMadde eklendi. ID: " + id);
                break;
        }
        envanter.add(nesne);
    }

    private static String olusturId() {
        return "Q-" + System.currentTimeMillis() % 100000 + "-" + (random.nextInt(900) + 100);
    }

    private static void tumEnvanteriListele() {
        if (envanter.isEmpty()) {
            System.out.println("Envanter bos.");
            return;
        }
        System.out.println("--- Envanter Durum Raporu ---");
        for (KuantumNesnesi n : envanter) {
            System.out.println(n.DurumBilgisi());
        }
    }

    private static KuantumNesnesi nesneBulById(String id) {
        for (KuantumNesnesi n : envanter) {
            if (n.getId().equals(id)) return n;
        }
        return null;
    }

    private static void nesneyiAnalizEt() throws KuantumCokusuException {
        String id = okuString("Analiz edilecek nesnenin ID'si: ");
        KuantumNesnesi n = nesneBulById(id);
        if (n == null) {
            System.out.println("Bu ID'ye sahip nesne bulunamadi.");
            return;
        }
        n.AnalizEt();
        System.out.println("Analiz tamamlandi. Yeni durum: " + n.DurumBilgisi());
    }

    private static void acilDurumSogutmasiYap() {
        String id = okuString("Soğutulacak nesnenin ID'si: ");
        KuantumNesnesi n = nesneBulById(id);
        if (n == null) {
            System.out.println("Bu ID'ye sahip nesne bulunamadi.");
            return;
        }
        if (n instanceof IKritik) {
            IKritik kritik = (IKritik) n;
            kritik.AcilDurumSogutmasi();
            System.out.println("Soğutma tamamlandi. Yeni durum: " + n.DurumBilgisi());
        } else {
            System.out.println("Bu nesne sogutulamaz!");
        }
    }
}
