import json
import os
from models import Musteri, Urun, Satis, DestekTalebi, Aktivite

DATA_FILE = "crm_data.json"

class CRMYoneticisi:
    def __init__(self):
        self.musteriler = {}   # musteri_id -> Musteri
        self.urunler = {}      # urun_id -> Urun
        self.satislar = {}     # satis_id -> Satis
        self.talepler = {}     # talep_id -> DestekTalebi
        self.aktiviteler = {}  # aktivite_id -> Aktivite
        
        self.verileri_yukle()

    def verileri_kaydet(self):
        data = {
            "musteriler": {k: v.to_dict() for k, v in self.musteriler.items()},
            "urunler": {k: v.to_dict() for k, v in self.urunler.items()},
            "satislar": {k: v.to_dict() for k, v in self.satislar.items()},
            "talepler": {k: v.to_dict() for k, v in self.talepler.items()},
            "aktiviteler": {k: v.to_dict() for k, v in self.aktiviteler.items()}
        }
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def verileri_yukle(self):
        if not os.path.exists(DATA_FILE):
            return
            
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                
            for k, v in data.get("musteriler", {}).items():
                self.musteriler[k] = Musteri.from_dict(v)
                
            for k, v in data.get("urunler", {}).items():
                self.urunler[k] = Urun.from_dict(v)
                
            for k, v in data.get("satislar", {}).items():
                self.satislar[k] = Satis.from_dict(v)
                
            for k, v in data.get("talepler", {}).items():
                self.talepler[k] = DestekTalebi.from_dict(v)
                
            for k, v in data.get("aktiviteler", {}).items():
                self.aktiviteler[k] = Aktivite.from_dict(v)
                
        except Exception as e:
            print(f"Veri yükleme hatası: {e}")

    # ID Üretici
    def generate_id(self, prefix, dictionary):
        sayi = len(dictionary) + 1
        while f"{prefix}{sayi:03d}" in dictionary:
            sayi += 1
        return f"{prefix}{sayi:03d}"

    # ---- MÜŞTERİ YÖNETİMİ ----
    def musteri_ekle(self, ad, soyad, telefon, email, sirket=""):
        musteri_id = self.generate_id("M", self.musteriler)
        yeni_musteri = Musteri(musteri_id, ad, soyad, telefon, email, sirket)
        self.musteriler[musteri_id] = yeni_musteri
        self.verileri_kaydet()
        return yeni_musteri

    def musteri_sil(self, musteri_id):
        if musteri_id in self.musteriler:
            del self.musteriler[musteri_id]
            # Müşteriye ait satış, talep ve aktiviteler de silinebilir ya da tutulabilir.
            self.verileri_kaydet()
            return True
        return False

    # ---- ÜRÜN YÖNETİMİ ----
    def urun_ekle(self, ad, kategori, fiyat, stok):
        urun_id = self.generate_id("U", self.urunler)
        yeni_urun = Urun(urun_id, ad, kategori, fiyat, stok)
        self.urunler[urun_id] = yeni_urun
        self.verileri_kaydet()
        return yeni_urun

    # ---- SATIŞ YÖNETİMİ ----
    def satis_ekle(self, musteri_id, urun_id, adet):
        if musteri_id not in self.musteriler or urun_id not in self.urunler:
            return None
        
        urun = self.urunler[urun_id]
        if urun.stok < adet:
            return "Yetersiz Stok"
            
        urun.stok_guncelle(-adet) # Stok azalt
        satis_id = self.generate_id("S", self.satislar)
        yeni_satis = Satis(satis_id, musteri_id, urun_id, adet, urun.fiyat)
        
        self.satislar[satis_id] = yeni_satis
        self.verileri_kaydet()
        return yeni_satis

    # ---- DESTEK TALEBİ YÖNETİMİ ----
    def talep_ekle(self, musteri_id, konu, aciklama):
        if musteri_id not in self.musteriler:
            return None
            
        talep_id = self.generate_id("T", self.talepler)
        yeni_talep = DestekTalebi(talep_id, musteri_id, konu, aciklama)
        self.talepler[talep_id] = yeni_talep
        self.verileri_kaydet()
        return yeni_talep

    def talep_durum_guncelle(self, talep_id, yeni_durum):
        if talep_id in self.talepler:
            self.talepler[talep_id].durum_guncelle(yeni_durum)
            self.verileri_kaydet()
            return True
        return False

    # ---- AKTİVİTE YÖNETİMİ ----
    def aktivite_ekle(self, musteri_id, tur, notlar):
        if musteri_id not in self.musteriler:
            return None
            
        aktivite_id = self.generate_id("A", self.aktiviteler)
        yeni_aktivite = Aktivite(aktivite_id, musteri_id, tur, notlar)
        self.aktiviteler[aktivite_id] = yeni_aktivite
        self.verileri_kaydet()
        return yeni_aktivite

    # ---- İSTATİSTİKLER ----
    def istatistikleri_getir(self):
        toplam_gelir = sum([s.toplam_fiyat for s in self.satislar.values()])
        acik_talepler = len([t for t in self.talepler.values() if t.durum == "Açık"])
        return {
            "Toplam Müşteri": len(self.musteriler),
            "Toplam Ürün": len(self.urunler),
            "Toplam Satış Adedi": len(self.satislar),
            "Toplam Gelir": f"{toplam_gelir:,.2f} ₺",
            "Açık Destek Talebi": acik_talepler
        }
