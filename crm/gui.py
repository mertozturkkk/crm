import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox
from data_manager import CRMYoneticisi

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class CRMApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Gelişmiş CRM Sistemi")
        self.geometry("1100x700")
        
        self.crm = CRMYoneticisi()
        
        # Ana TabView
        self.tab_view = ctk.CTkTabview(self)
        self.tab_view.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.tab_dashboard = self.tab_view.add("Dashboard")
        self.tab_musteriler = self.tab_view.add("Müşteriler")
        self.tab_urunler = self.tab_view.add("Ürünler")
        self.tab_satislar = self.tab_view.add("Satışlar")
        self.tab_talepler = self.tab_view.add("Destek Talepleri")
        self.tab_aktiviteler = self.tab_view.add("Aktiviteler")
        
        self.setup_dashboard()
        self.setup_musteriler()
        self.setup_urunler()
        self.setup_satislar()
        self.setup_talepler()
        self.setup_aktiviteler()

    # --- TREEVIEW STİLİ ---
    def style_treeview(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview",
                        background="#2a2d2e",
                        foreground="white",
                        rowheight=25,
                        fieldbackground="#343638")
        style.map('Treeview', background=[('selected', '#22559b')])

    # ================= DASHBOARD =================
    def setup_dashboard(self):
        self.lbl_title = ctk.CTkLabel(self.tab_dashboard, text="Genel Durum", font=ctk.CTkFont(size=24, weight="bold"))
        self.lbl_title.pack(pady=20)
        
        self.stats_frame = ctk.CTkFrame(self.tab_dashboard)
        self.stats_frame.pack(pady=20, padx=20, fill="x")
        
        self.lbl_stats = ctk.CTkLabel(self.stats_frame, text="", font=ctk.CTkFont(size=18), justify="left")
        self.lbl_stats.pack(pady=20, padx=20)
        
        self.btn_refresh = ctk.CTkButton(self.tab_dashboard, text="Yenile", command=self.refresh_dashboard)
        self.btn_refresh.pack(pady=10)
        
        self.refresh_dashboard()

    def refresh_dashboard(self):
        stats = self.crm.istatistikleri_getir()
        text = "\n".join([f"{k}: {v}" for k, v in stats.items()])
        self.lbl_stats.configure(text=text)

    # ================= MÜŞTERİLER =================
    def setup_musteriler(self):
        self.style_treeview()
        
        # Toolbar
        toolbar = ctk.CTkFrame(self.tab_musteriler)
        toolbar.pack(fill="x", pady=10)
        
        btn_ekle = ctk.CTkButton(toolbar, text="Yeni Müşteri", command=self.yeni_musteri_formu)
        btn_ekle.pack(side="left", padx=10)
        
        btn_yenile = ctk.CTkButton(toolbar, text="Yenile", command=self.load_musteriler)
        btn_yenile.pack(side="right", padx=10)

        # Tablo
        columns = ("ID", "Ad Soyad", "Telefon", "Email", "Şirket", "Tarih")
        self.tree_musteriler = ttk.Treeview(self.tab_musteriler, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree_musteriler.heading(col, text=col)
            self.tree_musteriler.column(col, width=150)
        self.tree_musteriler.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.load_musteriler()

    def load_musteriler(self):
        for item in self.tree_musteriler.get_children():
            self.tree_musteriler.delete(item)
        for m in self.crm.musteriler.values():
            self.tree_musteriler.insert("", "end", values=(m.musteri_id, m.tam_ad_getir(), m.telefon, m.email, m.sirket, m.kayit_tarihi))

    def yeni_musteri_formu(self):
        form = ctk.CTkToplevel(self)
        form.title("Yeni Müşteri Ekle")
        form.geometry("400x400")
        form.grab_set()

        ctk.CTkLabel(form, text="Ad:").pack(pady=5)
        entry_ad = ctk.CTkEntry(form, width=250)
        entry_ad.pack()

        ctk.CTkLabel(form, text="Soyad:").pack(pady=5)
        entry_soyad = ctk.CTkEntry(form, width=250)
        entry_soyad.pack()

        ctk.CTkLabel(form, text="Telefon:").pack(pady=5)
        entry_telefon = ctk.CTkEntry(form, width=250)
        entry_telefon.pack()

        ctk.CTkLabel(form, text="Email:").pack(pady=5)
        entry_email = ctk.CTkEntry(form, width=250)
        entry_email.pack()

        ctk.CTkLabel(form, text="Şirket:").pack(pady=5)
        entry_sirket = ctk.CTkEntry(form, width=250)
        entry_sirket.pack()

        def kaydet():
            if not entry_ad.get() or not entry_soyad.get():
                messagebox.showerror("Hata", "Ad ve Soyad zorunludur!")
                return
            self.crm.musteri_ekle(entry_ad.get(), entry_soyad.get(), entry_telefon.get(), entry_email.get(), entry_sirket.get())
            self.load_musteriler()
            self.refresh_dashboard()
            form.destroy()

        btn_kaydet = ctk.CTkButton(form, text="Kaydet", command=kaydet)
        btn_kaydet.pack(pady=20)

    # ================= ÜRÜNLER =================
    def setup_urunler(self):
        toolbar = ctk.CTkFrame(self.tab_urunler)
        toolbar.pack(fill="x", pady=10)
        
        btn_ekle = ctk.CTkButton(toolbar, text="Yeni Ürün", command=self.yeni_urun_formu)
        btn_ekle.pack(side="left", padx=10)
        
        btn_yenile = ctk.CTkButton(toolbar, text="Yenile", command=self.load_urunler)
        btn_yenile.pack(side="right", padx=10)

        columns = ("ID", "Ad", "Kategori", "Fiyat", "Stok")
        self.tree_urunler = ttk.Treeview(self.tab_urunler, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree_urunler.heading(col, text=col)
            self.tree_urunler.column(col, width=150)
        self.tree_urunler.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.load_urunler()

    def load_urunler(self):
        for item in self.tree_urunler.get_children():
            self.tree_urunler.delete(item)
        for u in self.crm.urunler.values():
            self.tree_urunler.insert("", "end", values=(u.urun_id, u.ad, u.kategori, f"{u.fiyat} ₺", u.stok))

    def yeni_urun_formu(self):
        form = ctk.CTkToplevel(self)
        form.title("Yeni Ürün Ekle")
        form.geometry("400x400")
        form.grab_set()

        ctk.CTkLabel(form, text="Ürün Adı:").pack(pady=5)
        entry_ad = ctk.CTkEntry(form, width=250)
        entry_ad.pack()

        ctk.CTkLabel(form, text="Kategori:").pack(pady=5)
        entry_kategori = ctk.CTkEntry(form, width=250)
        entry_kategori.pack()

        ctk.CTkLabel(form, text="Fiyat (₺):").pack(pady=5)
        entry_fiyat = ctk.CTkEntry(form, width=250)
        entry_fiyat.pack()

        ctk.CTkLabel(form, text="Stok:").pack(pady=5)
        entry_stok = ctk.CTkEntry(form, width=250)
        entry_stok.pack()

        def kaydet():
            try:
                fiyat = float(entry_fiyat.get())
                stok = int(entry_stok.get())
                self.crm.urun_ekle(entry_ad.get(), entry_kategori.get(), fiyat, stok)
                self.load_urunler()
                self.refresh_dashboard()
                form.destroy()
            except ValueError:
                messagebox.showerror("Hata", "Fiyat ve Stok sayısal olmalıdır!")

        btn_kaydet = ctk.CTkButton(form, text="Kaydet", command=kaydet)
        btn_kaydet.pack(pady=20)

    # ================= SATIŞLAR =================
    def setup_satislar(self):
        toolbar = ctk.CTkFrame(self.tab_satislar)
        toolbar.pack(fill="x", pady=10)
        
        btn_ekle = ctk.CTkButton(toolbar, text="Yeni Satış", command=self.yeni_satis_formu)
        btn_ekle.pack(side="left", padx=10)
        
        btn_yenile = ctk.CTkButton(toolbar, text="Yenile", command=self.load_satislar)
        btn_yenile.pack(side="right", padx=10)

        columns = ("Satış ID", "Müşteri", "Ürün", "Adet", "Toplam Fiyat", "Tarih")
        self.tree_satislar = ttk.Treeview(self.tab_satislar, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree_satislar.heading(col, text=col)
            self.tree_satislar.column(col, width=150)
        self.tree_satislar.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.load_satislar()

    def load_satislar(self):
        for item in self.tree_satislar.get_children():
            self.tree_satislar.delete(item)
        for s in self.crm.satislar.values():
            musteri = self.crm.musteriler.get(s.musteri_id)
            urun = self.crm.urunler.get(s.urun_id)
            m_ad = musteri.tam_ad_getir() if musteri else s.musteri_id
            u_ad = urun.ad if urun else s.urun_id
            self.tree_satislar.insert("", "end", values=(s.satis_id, m_ad, u_ad, s.adet, f"{s.toplam_fiyat} ₺", s.tarih))

    def yeni_satis_formu(self):
        form = ctk.CTkToplevel(self)
        form.title("Yeni Satış")
        form.geometry("400x350")
        form.grab_set()

        musteriler = [f"{k} - {v.tam_ad_getir()}" for k, v in self.crm.musteriler.items()]
        urunler = [f"{k} - {v.ad} (Stok: {v.stok})" for k, v in self.crm.urunler.items()]

        ctk.CTkLabel(form, text="Müşteri Seç:").pack(pady=5)
        combo_musteri = ctk.CTkComboBox(form, values=musteriler, width=250)
        combo_musteri.pack()

        ctk.CTkLabel(form, text="Ürün Seç:").pack(pady=5)
        combo_urun = ctk.CTkComboBox(form, values=urunler, width=250)
        combo_urun.pack()

        ctk.CTkLabel(form, text="Adet:").pack(pady=5)
        entry_adet = ctk.CTkEntry(form, width=250)
        entry_adet.pack()

        def kaydet():
            if not combo_musteri.get() or not combo_urun.get() or not entry_adet.get():
                return
            m_id = combo_musteri.get().split(" - ")[0]
            u_id = combo_urun.get().split(" - ")[0]
            
            try:
                adet = int(entry_adet.get())
                sonuc = self.crm.satis_ekle(m_id, u_id, adet)
                if sonuc == "Yetersiz Stok":
                    messagebox.showerror("Hata", "Yeterli stok yok!")
                elif sonuc:
                    self.load_satislar()
                    self.load_urunler() # Stok güncellendiği için listeyi yenile
                    self.refresh_dashboard()
                    form.destroy()
                else:
                    messagebox.showerror("Hata", "Satış yapılamadı.")
            except ValueError:
                messagebox.showerror("Hata", "Geçerli bir adet giriniz!")

        btn_kaydet = ctk.CTkButton(form, text="Satışı Tamamla", command=kaydet)
        btn_kaydet.pack(pady=20)

    # ================= DESTEK TALEPLERİ =================
    def setup_talepler(self):
        toolbar = ctk.CTkFrame(self.tab_talepler)
        toolbar.pack(fill="x", pady=10)
        
        btn_ekle = ctk.CTkButton(toolbar, text="Yeni Talep", command=self.yeni_talep_formu)
        btn_ekle.pack(side="left", padx=10)
        
        btn_yenile = ctk.CTkButton(toolbar, text="Yenile", command=self.load_talepler)
        btn_yenile.pack(side="right", padx=10)

        columns = ("Talep ID", "Müşteri", "Konu", "Açıklama", "Durum", "Tarih")
        self.tree_talepler = ttk.Treeview(self.tab_talepler, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree_talepler.heading(col, text=col)
            self.tree_talepler.column(col, width=150)
        self.tree_talepler.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.load_talepler()

    def load_talepler(self):
        for item in self.tree_talepler.get_children():
            self.tree_talepler.delete(item)
        for t in self.crm.talepler.values():
            musteri = self.crm.musteriler.get(t.musteri_id)
            m_ad = musteri.tam_ad_getir() if musteri else t.musteri_id
            self.tree_talepler.insert("", "end", values=(t.talep_id, m_ad, t.konu, t.aciklama, t.durum, t.tarih))

    def yeni_talep_formu(self):
        form = ctk.CTkToplevel(self)
        form.title("Yeni Destek Talebi")
        form.geometry("400x350")
        form.grab_set()

        musteriler = [f"{k} - {v.tam_ad_getir()}" for k, v in self.crm.musteriler.items()]
        
        ctk.CTkLabel(form, text="Müşteri Seç:").pack(pady=5)
        combo_musteri = ctk.CTkComboBox(form, values=musteriler, width=250)
        combo_musteri.pack()

        ctk.CTkLabel(form, text="Konu:").pack(pady=5)
        entry_konu = ctk.CTkEntry(form, width=250)
        entry_konu.pack()

        ctk.CTkLabel(form, text="Açıklama:").pack(pady=5)
        entry_aciklama = ctk.CTkEntry(form, width=250)
        entry_aciklama.pack()

        def kaydet():
            if not combo_musteri.get() or not entry_konu.get():
                return
            m_id = combo_musteri.get().split(" - ")[0]
            self.crm.talep_ekle(m_id, entry_konu.get(), entry_aciklama.get())
            self.load_talepler()
            self.refresh_dashboard()
            form.destroy()

        btn_kaydet = ctk.CTkButton(form, text="Kaydet", command=kaydet)
        btn_kaydet.pack(pady=20)

    # ================= AKTİVİTELER =================
    def setup_aktiviteler(self):
        toolbar = ctk.CTkFrame(self.tab_aktiviteler)
        toolbar.pack(fill="x", pady=10)
        
        btn_ekle = ctk.CTkButton(toolbar, text="Yeni Aktivite", command=self.yeni_aktivite_formu)
        btn_ekle.pack(side="left", padx=10)
        
        btn_yenile = ctk.CTkButton(toolbar, text="Yenile", command=self.load_aktiviteler)
        btn_yenile.pack(side="right", padx=10)

        columns = ("Akt. ID", "Müşteri", "Tür", "Notlar", "Tarih")
        self.tree_aktiviteler = ttk.Treeview(self.tab_aktiviteler, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree_aktiviteler.heading(col, text=col)
            self.tree_aktiviteler.column(col, width=150)
        self.tree_aktiviteler.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.load_aktiviteler()

    def load_aktiviteler(self):
        for item in self.tree_aktiviteler.get_children():
            self.tree_aktiviteler.delete(item)
        for a in self.crm.aktiviteler.values():
            musteri = self.crm.musteriler.get(a.musteri_id)
            m_ad = musteri.tam_ad_getir() if musteri else a.musteri_id
            self.tree_aktiviteler.insert("", "end", values=(a.aktivite_id, m_ad, a.tur, a.notlar, a.tarih))

    def yeni_aktivite_formu(self):
        form = ctk.CTkToplevel(self)
        form.title("Yeni Aktivite/Görüşme")
        form.geometry("400x350")
        form.grab_set()

        musteriler = [f"{k} - {v.tam_ad_getir()}" for k, v in self.crm.musteriler.items()]
        turler = ["Arama", "Toplantı", "Email", "Diğer"]

        ctk.CTkLabel(form, text="Müşteri Seç:").pack(pady=5)
        combo_musteri = ctk.CTkComboBox(form, values=musteriler, width=250)
        combo_musteri.pack()

        ctk.CTkLabel(form, text="Tür:").pack(pady=5)
        combo_tur = ctk.CTkComboBox(form, values=turler, width=250)
        combo_tur.pack()

        ctk.CTkLabel(form, text="Notlar:").pack(pady=5)
        entry_notlar = ctk.CTkEntry(form, width=250)
        entry_notlar.pack()

        def kaydet():
            if not combo_musteri.get() or not combo_tur.get():
                return
            m_id = combo_musteri.get().split(" - ")[0]
            self.crm.aktivite_ekle(m_id, combo_tur.get(), entry_notlar.get())
            self.load_aktiviteler()
            form.destroy()

        btn_kaydet = ctk.CTkButton(form, text="Kaydet", command=kaydet)
        btn_kaydet.pack(pady=20)
