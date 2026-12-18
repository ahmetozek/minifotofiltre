
import numpy as np
from PIL import Image, ImageFilter


# 1. Gri tonlama
def gri(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı gri tonlamaya çevirir."""

    g = (
        0.299 * d[:, :, 0]
        + 0.587 * d[:, :, 1]
        + 0.114 * d[:, :, 2]
    )

    g = g.astype(np.uint8)

    return np.stack([g, g, g], axis=2)


# 2. Parlaklık
def parlaklik(d: np.ndarray, miktar: int) -> np.ndarray:
    """Fotoğrafın parlaklığını artırır veya azaltır."""

    sonuc = d.astype(np.int16) + miktar

    return np.clip(sonuc, 0, 255).astype(np.uint8)


# 3. Negatif
def negatif(d: np.ndarray) -> np.ndarray:
    """Fotoğrafın renklerini tersine çevirir."""

    return (255 - d).astype(np.uint8)


# 4. Eşikleme
def esik(d: np.ndarray, t: int = 128) -> np.ndarray:
    """Fotoğrafı siyah beyaza dönüştürür."""

    g = gri(d)[:, :, 0]

    bw = np.where(g >= t, 255, 0).astype(np.uint8)

    return np.stack([bw, bw, bw], axis=2)


# 5. Sepya
def sepya(d: np.ndarray) -> np.ndarray:
    """Fotoğrafa eski fotoğraf görünümü verir."""

    r = d[:, :, 0]
    g = d[:, :, 1]
    b = d[:, :, 2]

    yr = 0.393 * r + 0.769 * g + 0.189 * b
    yg = 0.349 * r + 0.686 * g + 0.168 * b
    yb = 0.272 * r + 0.534 * g + 0.131 * b

    out = np.stack([yr, yg, yb], axis=2)

    return np.clip(out, 0, 255).astype(np.uint8)


# 6. Bulanıklaştırma
def bulanik(d: np.ndarray, yaricap: float = 3) -> np.ndarray:
    """Fotoğrafı bulanıklaştırır."""

    im = Image.fromarray(d)

    im = im.filter(
        ImageFilter.GaussianBlur(yaricap)
    )

    return np.array(im)


# 7. Kenar bulma
def kenar(d: np.ndarray) -> np.ndarray:
    """Fotoğrafın kenarlarını belirginleştirir."""

    im = Image.fromarray(d).convert("L")

    im = im.filter(ImageFilter.FIND_EDGES)

    k = np.array(im).astype(np.uint8)

    return np.stack([k, k, k], axis=2)


# 8. Döndürme
def dondur(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı 90 derece sağa döndürür."""

    return np.rot90(d, k=-1).copy()


# 9. Aynalama
def aynala(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı yatay olarak aynalar."""

    return np.fliplr(d).copy()


# 10. Keskinleştirme
def keskinlestir(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı keskinleştirir."""

    im = Image.fromarray(d)

    im = im.filter(ImageFilter.SHARPEN)

    return np.array(im)
