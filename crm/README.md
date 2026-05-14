# Gelişmiş CRM Sistemi (Müşteri İlişkileri Yönetimi)

Bu proje, Python ve Nesne Tabanlı Programlama (OOP) prensipleri kullanılarak geliştirilmiş modern ve kapsamlı bir Müşteri İlişkileri Yönetimi (CRM) uygulamasıdır. Projede yer alan sınıflar, "Proje 10: Basit CRM Sistemi" beklentilerinin üzerine genişletilmiş ve **CustomTkinter** kullanılarak modern bir arayüz ile zenginleştirilmiştir.

## Proje Geliştirme Adımları

1. **Proje Analizi:** Sistemin temel işlevleri belirlendi. Müşteriler, Ürünler, Satışlar, Talepler ve Aktiviteler olmak üzere çok boyutlu bir sistem kurgulandı.
2. **Sınıfların Tanımlanması:** Mevcut Müşteri, Satış ve DestekTalebi sınıflarına ek olarak Ürün ve Aktivite sınıfları eklendi. (Toplam 5 sınıf)
3. **Veri Yapıları:** Veriler RAM üzerinde Python Sözlük (`dict`) yapılarıyla kimliklere (`ID`) göre hızlı erişim sağlanacak şekilde tutuldu ve JSON formatında dosyaya kaydedildi.
4. **Arayüz Tasarımı:** Kullanıcı dostu, modern sekmeli (TabView) yapı içeren CustomTkinter kullanıldı.
5. **Kodlama & Test:** Sınıflar, arayüz bağlantıları tamamlandı ve test edildi.

## Kurulum ve Çalıştırma

1. Gerekli kütüphaneyi indirmek için terminalde şu komutu çalıştırın:
   ```bash
   pip install customtkinter
   ```
2. Programı başlatmak için:
   ```bash
   python main.py
   ```

## Sınıflar ve Özellikleri

### 1. Musteri (Müşteri)
- `musteri_id`, `ad`, `soyad`, `telefon`, `email`, `sirket`, `kayit_tarihi`
- Metodlar: `tam_ad_getir()`, `musteri_bilgisi()`, JSON Çevirici Metodlar.

### 2. Urun (Ürün)
- `urun_id`, `ad`, `kategori`, `fiyat`, `stok`
- Metodlar: `stok_guncelle()`, `urun_bilgisi()`, JSON Çevirici Metodlar.

### 3. Satis (Satış)
- `satis_id`, `musteri_id`, `urun_id`, `adet`, `fiyat`, `toplam_fiyat`, `tarih`
- Metodlar: `satis_ozeti()`, JSON Çevirici Metodlar.

### 4. DestekTalebi
- `talep_id`, `musteri_id`, `konu`, `aciklama`, `durum`, `tarih`
- Metodlar: `durum_guncelle()`, JSON Çevirici Metodlar.

### 5. Aktivite (Görüşme/Aktivite)
- `aktivite_id`, `musteri_id`, `tur`, `notlar`, `tarih`
- Metodlar: `aktivite_detayi()`, JSON Çevirici Metodlar.

## Sistem Kullanım Kılavuzu

- **Dashboard:** Sistemdeki toplam müşteri, ürün, açık talepler gibi verilerin özetini gösterir. "Yenile" butonu ile verileri güncelleyebilirsiniz.
- **Müşteriler Sekmesi:** "Yeni Müşteri" butonuna basarak sisteme müşteri ekleyebilir ve listeden görebilirsiniz.
- **Ürünler Sekmesi:** Satış yapılabilmesi için sisteme yeni ürün eklemeniz ve stok belirtmeniz gerekir.
- **Satışlar Sekmesi:** Kayıtlı bir müşteri ve ürün seçerek satış gerçekleştirebilirsiniz. (Uyarı: Yeterli ürün stoğu yoksa sistem satışa izin vermez.)
- **Destek Talepleri Sekmesi:** Müşteriler için şikayet veya destek konulu kayıtlar açabilirsiniz.
- **Aktiviteler Sekmesi:** Müşterilerle yapılan Toplantı, Arama gibi iletişim kayıtlarını tutabilirsiniz.

Tüm veriler `crm_data.json` isimli bir dosyada otomatik olarak saklanır ve uygulama yeniden başlatıldığında kaldığı yerden devam eder.
