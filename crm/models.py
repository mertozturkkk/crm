import datetime

class Musteri:
    def __init__(self, musteri_id, ad, soyad, telefon, email, sirket=""):
        self.musteri_id = musteri_id
        self.ad = ad
        self.soyad = soyad
        self.telefon = telefon
        self.email = email
        self.sirket = sirket
        self.kayit_tarihi = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def tam_ad_getir(self):
        return f"{self.ad} {self.soyad}"

    def musteri_bilgisi(self):
        return {
            "ID": self.musteri_id,
            "Ad Soyad": self.tam_ad_getir(),
            "Telefon": self.telefon,
            "Email": self.email,
            "Şirket": self.sirket,
            "Kayıt Tarihi": self.kayit_tarihi
        }
    
    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            musteri_id=data["musteri_id"],
            ad=data["ad"],
            soyad=data["soyad"],
            telefon=data["telefon"],
            email=data["email"],
            sirket=data.get("sirket", "")
        )
        obj.kayit_tarihi = data.get("kayit_tarihi", obj.kayit_tarihi)
        return obj


class Urun:
    def __init__(self, urun_id, ad, kategori, fiyat, stok):
        self.urun_id = urun_id
        self.ad = ad
        self.kategori = kategori
        self.fiyat = float(fiyat)
        self.stok = int(stok)

    def stok_guncelle(self, miktar):
        self.stok += miktar
        
    def urun_bilgisi(self):
        return f"[{self.urun_id}] {self.ad} - Kategori: {self.kategori} | Fiyat: {self.fiyat} ₺ | Stok: {self.stok}"

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        return cls(
            urun_id=data["urun_id"],
            ad=data["ad"],
            kategori=data["kategori"],
            fiyat=data["fiyat"],
            stok=data["stok"]
        )


class Satis:
    def __init__(self, satis_id, musteri_id, urun_id, adet, fiyat):
        self.satis_id = satis_id
        self.musteri_id = musteri_id
        self.urun_id = urun_id
        self.adet = int(adet)
        self.fiyat = float(fiyat)
        self.toplam_fiyat = self.adet * self.fiyat
        self.tarih = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def satis_ozeti(self):
        return f"Satış ID: {self.satis_id} | Müşteri ID: {self.musteri_id} | Ürün ID: {self.urun_id} | Adet: {self.adet} | Toplam: {self.toplam_fiyat} ₺"

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            satis_id=data["satis_id"],
            musteri_id=data["musteri_id"],
            urun_id=data["urun_id"],
            adet=data["adet"],
            fiyat=data["fiyat"]
        )
        obj.toplam_fiyat = data.get("toplam_fiyat", obj.toplam_fiyat)
        obj.tarih = data.get("tarih", obj.tarih)
        return obj


class DestekTalebi:
    def __init__(self, talep_id, musteri_id, konu, aciklama):
        self.talep_id = talep_id
        self.musteri_id = musteri_id
        self.konu = konu
        self.aciklama = aciklama
        self.durum = "Açık" # Açık, İnceleniyor, Kapalı
        self.tarih = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def durum_guncelle(self, yeni_durum):
        GECERLI_DURUMLAR = ["Açık", "İnceleniyor", "Kapalı"]
        if yeni_durum in GECERLI_DURUMLAR:
            self.durum = yeni_durum
            return True
        return False

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            talep_id=data["talep_id"],
            musteri_id=data["musteri_id"],
            konu=data["konu"],
            aciklama=data["aciklama"]
        )
        obj.durum = data.get("durum", "Açık")
        obj.tarih = data.get("tarih", obj.tarih)
        return obj


class Aktivite:
    def __init__(self, aktivite_id, musteri_id, tur, notlar):
        self.aktivite_id = aktivite_id
        self.musteri_id = musteri_id
        self.tur = tur # Arama, Toplantı, Email vb.
        self.notlar = notlar
        self.tarih = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def aktivite_detayi(self):
        return f"[{self.tarih}] {self.tur}: {self.notlar}"

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            aktivite_id=data["aktivite_id"],
            musteri_id=data["musteri_id"],
            tur=data["tur"],
            notlar=data["notlar"]
        )
        obj.tarih = data.get("tarih", obj.tarih)
        return obj
