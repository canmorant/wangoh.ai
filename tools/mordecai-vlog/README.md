# Mordecai vlog kalıbı

wangoh.com sosyal medya vlogları (yatay 1080p). Karakter, ses ve tarz onaylandı: değiştirme.
Tokyo örneği bu klasörde; video ve fotoğraflar depoda değil.

1. `senaryo.py`: metin (yalnız site rehberindeki bilgiler) ve okunuşlar.
2. `kat2.py`: Wikimedia Commons kategorilerinden adaylar (`kat.json`). Kareleri gözle ele; `plan.py` içinde seç, `python3 plan.py` indirir (`foto/`).
3. Ses: ElevenLabs, model `eleven_v4`, ses `tomkxGQGz4b1kE0EM722`: `python3 el.py`. Anahtar ortam ayarlarında (`api.elevenlabs.io`), koda yazılmaz.
   Ad ekranda "Mordecai", okunuşu MORDEKAY: metne `Mordeckay` yazılır (kullanıcı bunu onayladı; "Mordekay" h'ye, "Mor-de-kay" "Mordekey"e kayıyor).
   Onaylanan kayıtlar: giriş seed 5, kapanış seed 14, stability 0.6. Yeni videoda adın geçtiği cümleyi `ad.py` ile denetle ve kullanıcıya dinlet.
4. `foto/site.png` (rehberin mobil ekranı), `foto/logo.png` (`/icons/icon-512.png`) ve Inter yazı tipleri (`Inter-Black/Bold/SemiBold.otf`) gerekir.
5. Klasörde `python3 -m http.server 8123`, sonra `son.sh` (zaman çizelgesi, 4 parça çizim, ses).

Açıklamaya fotoğrafçı adlarını ve "seslendirme yapay zekâ" notunu koy.

## Dikey (Reels, TikTok, Facebook)

`buyuk.py` fotoğrafları `fotob/` içine büyük indirir, `dikey_x.py` kırpma odağıdır. `python veri.py dikey` (tam) ve `python veri.py dikey kisa` (3 dakikanın altı), sonra `dikey.sh`. Düzen `dikey.html`; yazılar uygulama düğmelerinin dışında durur.

## Paris bölümü (`paris/`)

`uret.py` ses → `topla.py`/`ind2.py`/`klip.py` görseller → `veri.py [dikey]` zaman çizelgesi → `yap.py` sayfalar → `hepsi.sh d|y` video. `harita.py` özgün şematik haritayı, `kart.cjs` dört paylaşım grafiğini üretir. Üst klasördeki ortak dosyaları (`vlog.html`, `dikey.html`, `muzik.py`, `kare.cjs`) kullanır; görsel ve ses dosyaları depoda değildir.
