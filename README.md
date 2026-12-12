# Tanahku

https://rahmat24434.github.io/tanahku/

Hitung luas tanah persegi panjang, trapesium, segitiga, segi empat tak beraturan, dan banyak sudut (koordinat), lalu lihat hasilnya dalam meter persegi, are, hektare, tumbak, bata, ru, ubin, bahu, rante, borong, dan satuan daerah lain. Ada juga konversi satuan dan hitung harga tanah.

Situs statis untuk GitHub Pages, tanpa server dan tanpa iklan. Dukung lewat [Saweria](https://saweria.co/raditsalju).

## Membangun ulang

```
python3 _src/build.py     # halaman, sitemap, manifest, dan service worker
python3 _src/gambar.py    # ikon dan og.png (perlu Playwright)
```

- `assets/js/bidang.js`: rumus luas dan gambar bidang tanah.
- `assets/js/satuan.js`: nilai satuan luas (satuan daerah bisa diubah pengguna).

Lisensi huruf ada di folder `LISENSI`.
