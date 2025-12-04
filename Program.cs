using System;
using System.Collections.Generic;
using System.Linq;
using KuantumKaosYoneticisi;

// Program.cs
public class Program
{
    // Envanteri tutmak için List<KuantumNesnesi> (Generic List) kullanıyoruz.
    private static List<KuantumNesnesi> Envanter = new List<KuantumNesnesi>();

    public static void Main(string[] args)
    {
        // Oyun Döngüsü
        try
        {
            while (true)
            {
                GosterMenuyu();

                // Kullanıcıdan seçimi al
                if (!int.TryParse(Console.ReadLine(), out int secim))
                {
                    Console.WriteLine("\nGeçersiz seçim. Lütfen 1-5 arası bir sayı girin.\n");
                    continue;
                }

                Console.Clear();

                switch (secim)
                {
                    case 1:
                        YeniNesneEkle();
                        break;
                    case 2:
                        TümEnvanteriListele();
                        break;
                    case 3:
                        NesneyiAnalizEt();
                        break;
                    case 4:
                        AcilDurumSogutmasiYap();
                        break;
                    case 5:
                        Console.WriteLine("Çıkış yapılıyor... Ambar kapatıldı.");
                        return; // Programı sonlandır
                    default:
                        Console.WriteLine("Geçersiz seçim.");
                        break;
                }

                // Her işlemden sonra bekleyip menüyü tekrar göster
                Console.WriteLine("\n--- İşlem Tamamlandı. Devam etmek için bir tuşa basın. ---");
                Console.ReadKey();
                Console.Clear();
            }
        }
        catch (KuantumCokusuException ex)
        {
            // Game Over: Hata yakalandığında programı sonlandır
            Console.Clear();
            Console.BackgroundColor = ConsoleColor.DarkRed;
            Console.ForegroundColor = ConsoleColor.White;
            Console.WriteLine("\n********************************************************");
            Console.WriteLine("********** SİSTEM ÇÖKTÜ! TAHLİYE BAŞLATILIYOR... **********");
            Console.WriteLine("********************************************************");
            Console.WriteLine($"\nHATA DETAYI: {ex.Message}");
            Console.ResetColor();
        }
        catch (Exception ex)
        {
            // Beklenmeyen diğer hatalar
            Console.WriteLine($"Beklenmeyen bir hata oluştu: {ex.Message}");
        }
    }

    private static void GosterMenuyu()
    {
        Console.WriteLine("================================");
        Console.WriteLine("KUANTUM AMBARI KONTROL PANELİ");
        Console.WriteLine("================================");
        Console.WriteLine($"Toplam Nesne: {Envanter.Count}");
        Console.WriteLine("1. Yeni Nesne Ekle (Rastgele)");
        Console.WriteLine("2. Tüm Envanteri Listele (Durum Raporu)");
        Console.WriteLine("3. Nesneyi Analiz Et (ID isteyerek)");
        Console.WriteLine("4. Acil Durum Soğutması Yap (Sadece IKritik olanlar için!)");
        Console.WriteLine("5. Çıkış");
        Console.WriteLine("--------------------------------");
        Console.Write("Seçiminiz: ");
    }

    private static void YeniNesneEkle()
    {
        Random rnd = new Random();
        int tip = rnd.Next(1, 4); // 1: VeriPaketi, 2: KaranlikMadde, 3: AntiMadde
        KuantumNesnesi yeniNesne;

        switch (tip)
        {
            case 1:
                yeniNesne = new VeriPaketi();
                break;
            case 2:
                yeniNesne = new KaranlikMadde();
                break;
            case 3:
                yeniNesne = new AntiMadde();
                break;
            default:
                return;
        }

        Envanter.Add(yeniNesne);
        Console.WriteLine($"\n*** Yeni Nesne Eklendi! Tipi: {yeniNesne.GetType().Name} - ID: {yeniNesne.ID} ***");
    }

    private static void TümEnvanteriListele()
    {
        if (Envanter.Count == 0)
        {
            Console.WriteLine("\nEnvanterde hiç nesne bulunmamaktadır.");
            return;
        }

        Console.WriteLine("\n--- ENVANTER DURUM RAPORU ---");
        foreach (var nesne in Envanter)
        {
            // Polimorfizm: Her nesnenin DurumBilgisi() metodu çağrılıyor.
            Console.WriteLine(nesne.DurumBilgisi());
        }
    }

    private static KuantumNesnesi NesneBul(string id)
    {
        // LINQ kullanarak nesneyi ID ile bul
        var nesne = Envanter.FirstOrDefault(n => n.ID.Equals(id, StringComparison.OrdinalIgnoreCase));
        if (nesne == null)
        {
            Console.WriteLine($"HATA: '{id}' ID'li nesne envanterde bulunamadı.");
        }
        return nesne;
    }

    private static void NesneyiAnalizEt()
    {
        Console.Write("Analiz edilecek nesnenin ID'sini girin: ");
        string id = Console.ReadLine();
        KuantumNesnesi nesne = NesneBul(id);

        if (nesne != null)
        {
            nesne.AnalizEt(); // Polimorfizm: Doğru AnalizEt metodu çağrılır.

            // Kritik Kontrol: Analiz sonrası stabilite 0 veya altına düştüyse hata fırlat.
            if (nesne.Stabilite <= 0)
            {
                throw new KuantumCokusuException(nesne.ID);
            }
        }
    }

    private static void AcilDurumSogutmasiYap()
    {
        Console.Write("Soğutulacak kritik nesnenin ID'sini girin: ");
        string id = Console.ReadLine();
        KuantumNesnesi nesne = NesneBul(id);

        if (nesne != null)
        {
            // Type Checking (Tip Kontrolü): Nesnenin IKritik olup olmadığını kontrol et.
            if (nesne is IKritik kritikNesne) // 'is' operatörü ile kontrol ve 'kritikNesne' değişkenine atama
            {
                kritikNesne.AcilDurumSogutmasi();
            }
            else
            {
                // Ödev gereksinimi: Sıradan VeriPaketi ise hata ver.
                Console.ForegroundColor = ConsoleColor.Red;
                Console.WriteLine($"\nHATA: {nesne.ID} ID'li nesne kritik değildir! Bu nesne soğutulamaz!");
                Console.ResetColor();
            }
        }
    }
}