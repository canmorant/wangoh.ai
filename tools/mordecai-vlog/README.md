# Mordecai vlog kalıbı

wangoh.com sosyal medya vlogları (yatay 1080p). Karakter, ses ve tarz onaylandı: değiştirme.
Tokyo örneği bu klasörde; video ve fotoğraflar depoda değil.

1. `senaryo.py`: metin (yalnız site rehberindeki bilgiler) ve okunuşlar.
2. `kat2.py`: Wikimedia Commons kategorilerinden adaylar (`kat.json`). Kareleri gözle ele; `plan.py` içinde seç, `python3 plan.py` indirir (`foto/`).
3. Ses: `pip install chatterbox-tts faster-whisper "setuptools<81"`, `HF_HUB_DISABLE_XET=1 python tts2.py`; bozuk cümleler için `tts3.py`. Kalınlaştırma `veri.py` içinde (pitch 0.925, tempo 1.05).
4. `foto/site.png` (rehberin mobil ekranı), `foto/logo.png` (`/icons/icon-512.png`) ve Inter yazı tipleri (`Inter-Black/Bold/SemiBold.otf`) gerekir.
5. Klasörde `python3 -m http.server 8123`, sonra `son.sh` (zaman çizelgesi, 4 parça çizim, ses).

Açıklamaya fotoğrafçı adlarını ve "seslendirme yapay zekâ" notunu koy.
