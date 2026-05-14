from data_manager import CRMYoneticisi

def seed():
    crm = CRMYoneticisi()
    
    # Mevcut verileri temizle
    crm.musteriler.clear()
    crm.urunler.clear()
    crm.satislar.clear()
    crm.talepler.clear()
    crm.aktiviteler.clear()

    print("Örnek Müşteriler ekleniyor...")
    m1 = crm.musteri_ekle("Ahmet", "Yılmaz", "05321234567", "ahmet@mail.com", "Yılmaz A.Ş.")
    m2 = crm.musteri_ekle("Ayşe", "Kaya", "05559876543", "ayse.kaya@mail.com", "Kaya Yazılım")
    m3 = crm.musteri_ekle("Mehmet", "Demir", "05441112233", "mehmet.d@mail.com", "Demir Lojistik")

    print("Örnek Ürünler ekleniyor...")
    u1 = crm.urun_ekle("Premium CRM Lisansı", "Yazılım", 5000.0, 100)
    u2 = crm.urun_ekle("Sunucu Kurulumu", "Hizmet", 2500.0, 50)
    u3 = crm.urun_ekle("Bulut Depolama (1 TB)", "Hizmet", 1200.0, 200)

    print("Örnek Satışlar ekleniyor...")
    crm.satis_ekle(m1.musteri_id, u1.urun_id, 2)
    crm.satis_ekle(m1.musteri_id, u2.urun_id, 1)
    crm.satis_ekle(m2.musteri_id, u3.urun_id, 5)

    print("Örnek Destek Talepleri ekleniyor...")
    crm.talep_ekle(m1.musteri_id, "Kurulum Hatası", "Sunucu kurulumu sırasında hata alıyoruz.")
    crm.talep_ekle(m2.musteri_id, "Şifre Sıfırlama", "Sisteme giriş yapamıyorum, şifremi unuttum.")

    print("Örnek Aktiviteler ekleniyor...")
    crm.aktivite_ekle(m1.musteri_id, "Toplantı", "Kurulum detayları konuşuldu.")
    crm.aktivite_ekle(m3.musteri_id, "Arama", "Yeni ürünlerimiz tanıtıldı, dönüş yapacaklar.")
    crm.aktivite_ekle(m2.musteri_id, "Email", "Şifre sıfırlama linki gönderildi.")

    print("Örnek veriler başarıyla eklendi ve crm_data.json dosyasına kaydedildi!")

if __name__ == "__main__":
    seed()
