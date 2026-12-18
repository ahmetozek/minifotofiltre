
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np

import filtreler as F


class MiniFotoFiltre:

    def __init__(self, kok):

        self.kok = kok
        self.kok.title("Mini Foto Filtre")
        self.kok.geometry("950x750")
        self.kok.configure(bg="#eeeeee")

        self.orijinal = None
        self.dizi = None
        self.tk_resim = None

        # Başlık
        baslik = tk.Label(
            kok,
            text="MİNİ FOTO FİLTRE",
            font=("Arial", 22, "bold"),
            bg="#eeeeee"
        )
        baslik.pack(pady=15)

        # Fotoğraf alanı
        self.resim_etiketi = tk.Label(
            kok,
            text="Henüz fotoğraf yüklenmedi",
            bg="white",
            font=("Arial", 14),
            width=65,
            height=18
        )
        self.resim_etiketi.pack(pady=10)

        # Fotoğraf yükleme butonu
        tk.Button(
            kok,
            text="Fotoğraf Yükle",
            command=self.fotograf_yukle,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12, "bold"),
            width=20
        ).pack(pady=10)

        # Filtre butonlarının alanı
        self.cerceve = tk.Frame(
            kok,
            bg="#eeeeee"
        )
        self.cerceve.pack(pady=10)

        self.butonlari_olustur()

    # Fotoğraf yükleme
    def fotograf_yukle(self):

        dosya = filedialog.askopenfilename(
            filetypes=[
                ("Resim Dosyaları",
                 "*.png *.jpg *.jpeg *.bmp")
            ]
        )

        if not dosya:
            return

        try:
            im = Image.open(dosya).convert("RGB")

            self.orijinal = np.array(im).copy()
            self.dizi = self.orijinal.copy()

            self.goster()

        except Exception as hata:
            messagebox.showerror(
                "Fotoğraf Hatası",
                str(hata)
            )

    # Fotoğrafı ekranda göster
    def goster(self):

        if self.dizi is None:
            return

        im = Image.fromarray(self.dizi)

        im.thumbnail((700, 380))

        self.tk_resim = ImageTk.PhotoImage(im)

        self.resim_etiketi.config(
            image=self.tk_resim,
            text="",
            width=0,
            height=0
        )

    # Filtre uygulama
    def uygula(self, fn):

        if self.dizi is None:
            messagebox.showwarning(
                "Uyarı",
                "Önce bir fotoğraf yüklemelisiniz!"
            )
            return

        try:
            sonuc = fn(self.dizi.copy())
            sonuc = np.asarray(sonuc)

            if sonuc.ndim != 3 or sonuc.shape[2] != 3:
                raise ValueError(
                    "Filtre sonucu RGB görüntü olmalıdır."
                )

            self.dizi = np.clip(
                sonuc, 0, 255
            ).astype(np.uint8)

            self.goster()

        except Exception as hata:
            messagebox.showerror(
                "Filtre Hatası",
                str(hata)
            )

    # Orijinal fotoğrafa dön
    def sifirla(self):

        if self.orijinal is None:
            messagebox.showwarning(
                "Uyarı",
                "Önce bir fotoğraf yüklemelisiniz!"
            )
            return

        self.dizi = self.orijinal.copy()
        self.goster()

    # Butonları oluştur
    def butonlari_olustur(self):

        butonlar = [
            ("Gri", lambda: self.uygula(F.gri)),
            ("Parlak +", lambda: self.uygula(
                lambda d: F.parlaklik(d, 40))),
            ("Parlak -", lambda: self.uygula(
                lambda d: F.parlaklik(d, -40))),
            ("Negatif", lambda: self.uygula(F.negatif)),

            ("Eşikle", lambda: self.uygula(F.esik)),
            ("Sepya", lambda: self.uygula(F.sepya)),
            ("Bulanık", lambda: self.uygula(F.bulanik)),
            ("Kenar", lambda: self.uygula(F.kenar)),

            ("Döndür", lambda: self.uygula(F.dondur)),
            ("Aynala", lambda: self.uygula(F.aynala)),
            ("Keskinleştir", lambda: self.uygula(
                F.keskinlestir)),
            ("Orijinale Dön", self.sifirla)
        ]

        for i, (isim, komut) in enumerate(butonlar):

            tk.Button(
                self.cerceve,
                text=isim,
                command=komut,
                width=18,
                height=2,
                bg="#333333",
                fg="white",
                font=("Arial", 10, "bold")
            ).grid(
                row=i // 4,
                column=i % 4,
                padx=5,
                pady=5
            )


# Ana programı başlat
if __name__ == "__main__":

    kok = tk.Tk()

    uygulama = MiniFotoFiltre(kok)

    kok.mainloop()
