#!/usr/bin/env python3
"""Membangun situs statis Tanahku (GitHub Pages: urusanku.id/tanahku/).
Jalankan dari akar repo:  python3 _src/build.py
"""
import hashlib, html, json, os, re, datetime

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITUS = "https://urusanku.id/tanahku/"
SAWERIA = "https://saweria.co/raditsalju"
HARI_INI = datetime.date.today().isoformat()
SAUDARA = [
    ("https://urusanku.id/suratku/", "Suratku", "Surat kuasa, kuitansi, dan nota siap cetak"),
    ("https://urusanku.id/hitungku/", "Hitungku", "Kalkulator gaji, PPh 21, dan THR"),
    ("https://urusanku.id/alatku/", "Alatku", "Kompres PDF dan foto, ubah ukuran gambar"),
    ("https://urusanku.id/pasfotoku/", "PasFotoku", "Ganti latar pas foto merah atau biru"),
    ("https://urusanku.id/cvku/", "CVku", "Buat CV ATS dan surat lamaran"),
    ("https://urusanku.id/siapcpns/", "SiapCPNS", "Latihan soal dan simulasi CAT"),
    ("https://urusanku.id/psikotesku/", "Psikotesku", "Latihan psikotes Kraepelin dan Pauli"),
    ("https://urusanku.id/pangkatku/", "Pangkatku", "Angka kredit, kenaikan pangkat, dan pensiun PNS"),
    ("https://urusanku.id/bendaharaku/", "Bendaharaku", "Hitung pajak belanja dan honorarium"),
]
SUMBER_SATUAN = [
    ("Kumparan (99.co): satuan ukur tanah lokal dan internasional", "https://kumparan.com/99co/cara-mengukur-tanah-berdasarkan-satuan-lokal-dan-internasional-1553761692512921269"),
    ("Wikipedia: Indonesian units of measurement", "https://en.wikipedia.org/wiki/Indonesian_units_of_measurement"),
    ("Akurat: ukuran 1 bata", "https://akurat.co/pendidikan/800094/ukuran-1-bata-berapa-meter-ini-hitungan-resmi-satuan-tanah-di-pulau-jawa-tahun-2025"),
]


def baca(p, mode="r"):
    with open(os.path.join(AKAR, p), mode) as f:
        return f.read()


def tulis(p, isi):
    full = os.path.join(AKAR, p)
    os.makedirs(os.path.dirname(full) or AKAR, exist_ok=True)
    with open(full, "wb" if isinstance(isi, bytes) else "w", encoding=None if isinstance(isi, bytes) else "utf-8") as f:
        f.write(isi)


def sidik(b):
    return hashlib.sha1(b if isinstance(b, bytes) else b.encode()).hexdigest()[:10]


URUT = ["satuan", "bidang", "app"]
V = {}
for n in URUT:
    p = f"assets/js/{n}.js"
    s = re.sub(r"from '\./([\w-]+)\.js(\?v=[0-9a-f]+)?'", lambda m: f"from './{m.group(1)}.js?v={V[m.group(1)]}'", baca(p))
    tulis(p, s)
    V[n] = sidik(s)
V["css"] = sidik(baca("assets/css/style.css"))
VERSI = sidik(json.dumps(V, sort_keys=True))


def angka(x, d=2):
    s = f"{x:,.{d}f}".rstrip("0").rstrip(".") if d else f"{x:,.0f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


LOGO = ('<svg viewBox="0 0 34 34" aria-hidden="true"><path d="M4 9 25 4l5 19-19 7z" fill="#CFE0B4" stroke="#4E6B32" stroke-width="2.2" stroke-linejoin="round"/>'
        '<rect x="7" y="25.5" width="22" height="6" rx="1.5" fill="#F6C915" stroke="#C9A000"/><path d="M11 25.5v3M15 25.5v2M19 25.5v3M23 25.5v2" stroke="#2B2419" stroke-width="1"/>'
        '<circle cx="4" cy="9" r="3" fill="#C63A2B" stroke="#fff" stroke-width="1.2"/><circle cx="25" cy="4" r="3" fill="#C63A2B" stroke="#fff" stroke-width="1.2"/></svg>')
NAV = [("", "Hitung luas"), ("konversi-satuan-luas-tanah/", "Konversi satuan"), ("harga-tanah/", "Harga tanah"), ("cara-menghitung-luas-tanah/", "Cara menghitung")]

# id, nama, m2, judul halaman (kata), daerah, isi khusus (paragraf), faq tambahan
SATUAN = [
    ("tumbak", "tumbak", 14, "Jawa Barat dan Banten",
     "Tumbak dipakai di Jawa Barat dan Banten, terutama di daerah berbahasa Sunda. Nilai yang paling umum adalah 14 m². Sebagian orang memakai 14,0625 m², yaitu luas persegi 3,75 × 3,75 meter.",
     [("Kenapa ada yang menyebut 1 tumbak 14,0625 m²?", "Angka itu berasal dari persegi 3,75 × 3,75 meter. Selisihnya kecil untuk tanah sempit, tetapi terasa pada tanah yang luas. Sepakati nilai yang dipakai sebelum menghitung harga.")]),
    ("bata", "bata", 14, "Jawa Barat dan sekitar Jakarta",
     "Bata dipakai di Jawa Barat dan sekitar Jakarta. Satu bata umumnya disamakan dengan 14 m², sama dengan tumbak.",
     [("Apakah bata sama dengan tumbak?", "Di banyak tempat keduanya dianggap sama, yaitu 14 m². Tetap tanyakan nilai yang dipakai penjual karena kebiasaan tiap daerah bisa berbeda.")]),
    ("ru", "ru", 14, "Jawa Tengah dan Jawa Timur",
     "Ru berasal dari kata Belanda roede dan dipakai di Jawa Tengah dan Jawa Timur. Satu ru umumnya 14 m²; ada juga yang memakai sekitar 14,1 m².",
     [("Apakah ru sama dengan ubin?", "Ya, di banyak daerah ru dan ubin dianggap sama, sekitar 14 m².")]),
    ("ubin", "ubin", 14, "Jawa Tengah dan Yogyakarta",
     "Ubin dipakai di Jawa Tengah dan Yogyakarta, dan nilainya setara dengan ru. Umumnya 1 ubin = 14 m², kadang 14,0625 m².",
     [("Berapa ubin dalam satu bahu?", "Sekitar 500 ubin. Karena itu satu bahu kira-kira 7.000 m².")]),
    ("bahu", "bahu", 7096.5, "Jawa dan sebagian Kalimantan",
     "Bahu (juga ditulis bau atau bouw) adalah satuan untuk sawah dan kebun yang luas. Definisi resminya pada masa Hindia Belanda adalah 7.096,5 m², kira-kira 500 ubin. Dalam percakapan sering dibulatkan menjadi sekitar 7.000 m².",
     [("Apakah 1 bahu sama dengan 1 hektare?", "Tidak. Satu bahu sekitar 0,71 hektare, jadi lebih kecil dari satu hektare.")]),
    ("rante", "rante", 400, "Sumatera Utara",
     "Rante dipakai di Sumatera Utara, terutama di Medan dan sekitarnya. Satu rante umumnya 400 m², setara persegi 20 × 20 meter. Jangan tertukar dengan rantai di perkebunan Sumatera yang sekitar 405 m².",
     [("Berapa rante dalam satu hektare?", "Dengan 1 rante = 400 m², satu hektare sama dengan 25 rante.")]),
    ("borong", "borong", 10000 / 6, "Kalimantan Barat",
     "Borong dipakai di Kalimantan Barat. Satu borong sama dengan 1/6 hektare, sekitar 1.666,67 m². Di daerah lain di Kalimantan nilainya bisa berbeda, jadi tanyakan kebiasaan setempat lalu ubah nilainya di kalkulator.",
     [("Ada satuan lain dari Kalimantan Barat?", "Ada anggar, yaitu 1/33 hektare atau sekitar 303 m². Satuan ini juga tersedia di konversi satuan.")]),
    ("are", "are", 100, None,
     "Are adalah satuan luas metrik. Satu are sama dengan 100 m², dan seratus are sama dengan satu hektare. Are sering dipakai untuk kavling dan sawah berukuran sedang.",
     [("Berapa are dalam satu hektare?", "100 are.")]),
    ("ha", "hektare", 10000, None,
     "Hektare adalah satuan luas metrik untuk lahan besar seperti sawah, kebun, dan perkebunan. Satu hektare sama dengan 10.000 m² atau 100 are. Bentuk baku dalam bahasa Indonesia adalah hektare, meskipun sering ditulis hektar.",
     [("Berapa meter persegi setengah hektare?", "5.000 m²."), ("Berapa tumbak dalam satu hektare?", "Dengan 1 tumbak = 14 m², satu hektare sekitar 714 tumbak.")]),
]
SLUG_SATUAN = {i: ("hektare/" if i == "ha" else i + "/") for i, *_ in SATUAN}


def daftar_satuan(akar, kecuali=None):
    return '<ul class="satuan-daftar">' + "".join(
        f'<li><a href="{akar}{SLUG_SATUAN[i]}"><b>1 {n}</b><span>{angka(m2)} m²</span></a></li>' for i, n, m2, *_ in SATUAN if i != kecuali) + "</ul>"


def saudara_html():
    return '<div class="saudara">' + "".join(f'<a href="{u}" target="_blank" rel="noopener"><strong>{n}</strong><span>{d}</span></a>' for u, n, d in SAUDARA) + "</div>"


def faq(d):
    return '<dl class="faq">' + "".join(f"<dt>{q}</dt><dd>{a}</dd>" for q, a in d) + "</dl>"


def sumber(d):
    return '<p class="sumber">Sumber: ' + "; ".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in d) + ".</p>"


IKON = {
    "persegi": '<svg viewBox="0 0 40 34"><rect x="4" y="6" width="32" height="22"/></svg>',
    "trapesium": '<svg viewBox="0 0 40 34"><path d="M10 6h20l7 22H3z"/></svg>',
    "segitiga": '<svg viewBox="0 0 40 34"><path d="M20 4 37 30H3z"/></svg>',
    "segiempat": '<svg viewBox="0 0 40 34"><path d="M6 8 30 4l6 24-28 3z"/></svg>',
    "koordinat": '<svg viewBox="0 0 40 34"><path d="M4 12 16 4l18 6 2 14-14 7L6 26z"/></svg>',
}
NAMA_BENTUK = [("persegi", "Persegi panjang"), ("trapesium", "Trapesium"), ("segitiga", "Segitiga"), ("segiempat", "Segi empat tak beraturan"), ("koordinat", "Banyak sudut")]


def kalkulator(h1, lede):
    ubin = "".join(f'<label><input type="radio" name="bentuk" value="{b}"><span class="ubin-bentuk">{IKON[b]}{n}</span></label>' for b, n in NAMA_BENTUK)
    return f"""
<section class="kalkulator" id="kalkulator" aria-labelledby="judul">
  <div class="kalkulator-kepala"><h1 id="judul">{h1}</h1><p class="lede">{lede}</p></div>
  <div>
    <fieldset class="bentuk-pilih"><legend>Bentuk tanah</legend><div class="bentuk-daftar">{ubin}</div></fieldset>
    <p class="catatan-bentuk"></p>
    <div class="isian"></div>
    <div class="hasil" aria-live="polite"></div>
  </div>
  <div class="lahan-wadah">
    <div class="lahan"></div>
    <p class="lahan-ket">Gambar mengikuti ukuran yang kamu isi, dengan skala menyesuaikan layar.</p>
  </div>
</section>"""


def blok_harga(akar, ikut=True):
    luas = "" if ikut else """<div class="medan"><label for="h-luas">Luas tanah</label><input id="h-luas" type="text" inputmode="decimal"></div>
      <div class="medan"><label for="h-satuan-luas">Satuan luas</label><select id="h-satuan-luas"></select></div>"""
    return f"""
<section class="blok-harga" data-harga{' data-ikut="kalkulator"' if ikut else ''} aria-labelledby="judul-harga">
  <h2 id="judul-harga">{'Hitung harganya' if ikut else 'Hitung harga tanah'}</h2>
  <div class="harga-isi">{luas}
    <div class="medan"><label for="h-harga">Harga</label><input id="h-harga" type="text" inputmode="decimal" placeholder="Contoh: 1.500.000"></div>
    <div class="medan"><label for="h-basis">Harga itu untuk</label><select id="h-basis"></select></div>
  </div>
  <div class="hasil-harga" aria-live="polite"></div>
</section>"""


def konversi_ui(dari="m2", jawaban=""):
    return f"""
<div id="konversi" data-dari="{dari}">
  {jawaban}
  <div class="konversi-isi">
    <div class="medan"><label for="k-jumlah">Jumlah</label><input id="k-jumlah" type="text" inputmode="decimal" value="1"></div>
    <div class="medan"><label for="k-satuan">Satuan</label><select id="k-satuan"></select></div>
  </div>
  <div class="tabel-wadah"><table class="tabel-konversi"><thead><tr><th>Satuan</th><th style="text-align:right">Hasil</th></tr></thead><tbody></tbody></table></div>
  <details class="ubah"><summary>Ubah nilai satuan daerah</summary><p class="kecil" style="margin-top:8px">Nilai satuan daerah tidak seragam. Bila di daerahmu berbeda, ubah di sini. Perubahan tersimpan di perangkatmu dan dipakai di semua halaman Tanahku.</p><div class="ubah-satuan"></div></details>
</div>"""


# ---------------------------------------------------------------- halaman
def h_beranda(akar):
    alat = kalkulator("Hitung luas tanah", "Pilih bentuk tanah, isi ukurannya dalam meter, lalu lihat luasnya dalam meter persegi, are, hektare, tumbak, bata, ru, dan satuan daerah lain.") + blok_harga(akar)
    isi = f"""
<section><h2>Cara mengukur tanah dengan meteran</h2>
<ol>
<li>Cari patok atau tanda batas di setiap sudut tanah.</li>
<li>Ukur setiap sisi dari patok ke patok dengan meteran gulung, tarik lurus dan kencang.</li>
<li>Untuk tanah yang tidak persegi, ukur juga satu diagonal dari sudut ke sudut yang berseberangan.</li>
<li>Catat ukuran berurutan mengelilingi tanah, lalu masukkan ke kalkulator di atas.</li>
</ol>
<p>Tanah bersertifikat sudah punya luas resmi hasil pengukuran kantor pertanahan. Kalkulator ini berguna untuk memeriksa, menaksir, atau membagi tanah sebelum diukur ulang secara resmi. Rumus lengkapnya ada di <a href="{akar}cara-menghitung-luas-tanah/">cara menghitung luas tanah</a>.</p></section>
<section><h2>Satuan luas tanah di berbagai daerah</h2>
<p>Nilai yang paling umum dipakai. Ketuk satuan untuk tabel konversi lengkap.</p>{daftar_satuan(akar)}</section>"""
    return {"slug": "", "judul": "Tanahku: Hitung Luas Tanah dan Konversi Tumbak, Bata, Ru, Hektare",
            "desk": "Hitung luas tanah persegi, trapesium, segitiga, atau tidak beraturan. Lihat hasilnya dalam m², are, hektare, tumbak, bata, ru, ubin, dan satuan daerah lain.",
            "jenis": "alat", "alat": alat, "isi": isi}


def h_konversi(akar):
    baris = "".join(f"<tr><td>1 {n}</td><td>{d or 'Satuan metrik'}</td><td class=\"angka\">{angka(m2)} m²</td></tr>" for i, n, m2, d, *_ in SATUAN)
    alat = f"""
<section class="alat-konversi" aria-labelledby="judul"><h1 id="judul">Konversi satuan luas tanah</h1>
<p class="lede">Ubah luas dari satu satuan ke semua satuan lain, termasuk tumbak, bata, ru, ubin, bahu, rante, dan borong.</p>
{konversi_ui()}</section>"""
    isi = f"""
<section><h2>Daftar satuan</h2>
<div class="tabel-wadah"><table><thead><tr><th>Satuan</th><th>Daerah</th><th style="text-align:right">Meter persegi</th></tr></thead><tbody>{baris}
<tr><td>1 sangga</td><td>Jawa (5 ru)</td><td class="angka">70 m²</td></tr>
<tr><td>1 rakit</td><td>pantai utara Jawa</td><td class="angka">1.000 m²</td></tr>
<tr><td>1 rantai</td><td>perkebunan di Sumatera</td><td class="angka">404,69 m²</td></tr>
<tr><td>1 anggar</td><td>Kalimantan Barat</td><td class="angka">303,03 m²</td></tr>
</tbody></table></div>
<p>Satuan daerah tidak diatur secara baku, sehingga nilainya bisa berbeda antardesa. Untuk jual beli, sepakati nilai yang dipakai dan tuliskan luasnya dalam meter persegi.</p>
{sumber(SUMBER_SATUAN)}</section>"""
    return {"slug": "konversi-satuan-luas-tanah/", "judul": "Konversi Satuan Luas Tanah: Tumbak, Bata, Ru, Ubin, Hektare | Tanahku",
            "desk": "Konversi luas tanah antara m², are, hektare, tumbak, bata, ru, ubin, bahu, rante, dan borong. Nilai satuan daerah bisa diubah sesuai kebiasaan setempat.",
            "jenis": "alat", "alat": alat, "isi": isi}


def h_satuan(sid, nama, m2, daerah, teks, faq_tambah):
    def fn(akar):
        jumlah = [1, 2, 3, 4, 5, 10, 15, 20, 25, 50, 100]
        tabel = "".join(f'<tr><td>{j} {nama}</td><td class="angka" data-jumlah="{j}">{angka(j * m2, 4)} m²</td></tr>' for j in jumlah)
        balik = "".join(f"<tr><td>{angka(x)} m²</td><td class=\"angka\">{angka(x / m2, 3)} {nama}</td></tr>" for x in (100, 200, 250, 300, 500, 1000, 5000, 10000) if x / m2 >= 0.01)
        jawaban = f'<p class="jawaban">1 {nama} = {angka(m2)} m²</p>'
        alat = f"""
<section class="alat-konversi" aria-labelledby="judul"><h1 id="judul">1 {nama} berapa meter persegi?</h1>
<p class="lede">{teks}</p>
{konversi_ui(sid, jawaban)}</section>"""
        isi = f"""
<section><h2>Tabel {nama} ke meter persegi</h2>
<div class="tabel-wadah"><table data-tabel-satuan="{sid}"><thead><tr><th>{nama.capitalize()}</th><th style="text-align:right">Meter persegi</th></tr></thead><tbody>{tabel}</tbody></table></div></section>
<section><h2>Meter persegi ke {nama}</h2>
<div class="tabel-wadah"><table><thead><tr><th>Meter persegi</th><th style="text-align:right">{nama.capitalize()}</th></tr></thead><tbody>{balik}</tbody></table></div>
<p class="kecil">Tabel ini memakai 1 {nama} = {angka(m2)} m². Tabel di atasnya mengikuti nilai yang kamu atur di bagian ubah nilai satuan.</p></section>
<section><h2>Pertanyaan umum</h2>{faq(faq_tambah + [("Bagaimana menghitung luas tanah dalam " + nama + "?", f"Hitung dulu luasnya dalam meter persegi, lalu bagi dengan {angka(m2)}. Kalkulator di <a href=\"{akar}\">halaman utama</a> melakukannya otomatis untuk berbagai bentuk tanah.")])}</section>
<section><h2>Satuan lain</h2>{daftar_satuan(akar, kecuali=sid)}{sumber(SUMBER_SATUAN) if daerah else ''}</section>"""
        return {"slug": SLUG_SATUAN[sid], "judul": f"1 {nama.capitalize()} Berapa Meter Persegi? Konversi {nama.capitalize()} ke m² | Tanahku",
                "desk": f"1 {nama} = {angka(m2)} m². Konversi {nama} ke meter persegi, are, hektare, dan satuan lain, lengkap dengan tabel{' dan catatan untuk ' + daerah if daerah else ''}.",
                "jenis": "alat", "alat": alat, "isi": isi}
    fn.__name__ = "h_" + sid
    return fn


def kepala_artikel(h1, lede):
    return f'<section class="isi" style="padding-top:40px;padding-bottom:0"><h1 id="judul">{h1}</h1><p class="lede">{lede}</p></section>'


def h_cara(akar):
    isi = f"""
<section><h2>Persegi panjang</h2><p class="rumus">Luas = panjang × lebar</p>
<p>Tanah 20 × 12 meter luasnya 240 m², atau sekitar 17,14 tumbak.</p></section>
<section><h2>Trapesium</h2><p class="rumus">Luas = (sisi sejajar depan + sisi sejajar belakang) ÷ 2 × jarak keduanya</p>
<p>Bentuk ini umum pada kavling yang lebar depannya berbeda dengan lebar belakang. Jaraknya diukur tegak lurus terhadap kedua sisi sejajar, bukan menyusuri sisi miring.</p></section>
<section><h2>Segitiga dari tiga sisi</h2><p class="rumus">s = (a + b + c) ÷ 2, lalu Luas = √(s × (s − a) × (s − b) × (s − c))</p>
<p>Rumus Heron ini berguna karena di lapangan yang mudah diukur adalah panjang sisi, bukan tinggi segitiga.</p></section>
<section><h2>Tanah tidak beraturan</h2>
<p>Bagi tanah menjadi beberapa segitiga dengan menarik diagonal dari sudut ke sudut. Untuk tanah bersudut empat, ukur keempat sisi dan satu diagonal, lalu hitung luas dua segitiganya dengan rumus Heron dan jumlahkan. Pilih <strong>Segi empat tak beraturan</strong> di <a href="{akar}">kalkulator</a> untuk menghitungnya otomatis.</p>
<p>Untuk tanah dengan lebih banyak sudut, tentukan satu titik acuan, ukur posisi setiap sudut ke arah timur dan utara dari titik itu, lalu masukkan sebagai koordinat pada pilihan <strong>Banyak sudut</strong>. Luasnya dihitung dengan rumus koordinat, yang juga dipakai pada peta digital.</p></section>
<section><h2>Tips agar hasilnya mendekati luas resmi</h2>
<ul>
<li>Ukur dari pusat patok ke pusat patok, bukan dari pagar atau tembok yang bisa bergeser.</li>
<li>Pada tanah yang terlihat persegi, ukur kedua diagonalnya. Bila panjangnya berbeda jauh, sudutnya tidak siku dan sebaiknya dihitung sebagai segi empat tak beraturan.</li>
<li>Tarik meteran lurus dan kencang. Meteran yang melendut membuat sisi terbaca lebih panjang.</li>
<li>Luas di sertifikat adalah hasil pengukuran kantor pertanahan. Selisih kecil dengan hasil meteran biasa itu wajar; untuk keperluan hukum, ajukan pengukuran ulang resmi.</li>
</ul></section>"""
    return {"slug": "cara-menghitung-luas-tanah/", "judul": "Cara Menghitung Luas Tanah Tidak Beraturan, Trapesium, dan Segitiga | Tanahku",
            "desk": "Rumus luas tanah persegi panjang, trapesium, segitiga dari tiga sisi, dan tanah tidak beraturan, dengan contoh dan tips mengukur pakai meteran.",
            "jenis": "artikel", "alat": kepala_artikel("Cara menghitung luas tanah", "Rumus untuk setiap bentuk tanah, termasuk yang tidak beraturan, dan cara mengukurnya di lapangan."), "isi": isi}


def h_harga(akar):
    alat = f"""<section class="alat-konversi" style="padding-bottom:0"><h1 id="judul">Hitung harga tanah</h1>
<p class="lede">Ketahui harga total dari harga per meter persegi, atau sebaliknya. Harga per tumbak, per are, dan per hektare juga bisa dihitung.</p></section>""" + blok_harga(akar, ikut=False)
    isi = f"""
<section><h2>Membandingkan harga tanah</h2>
<p>Harga tanah paling mudah dibandingkan dalam rupiah per meter persegi. Bila penjual menyebut harga per tumbak, per bata, atau per are, ubah dulu ke harga per meter persegi supaya bisa dibandingkan dengan tanah lain.</p>
<p>Nilai jual objek pajak (NJOP) yang tercantum di SPPT PBB adalah dasar pengenaan pajak, dan bisa berbeda dari harga pasar. Untuk menaksir harga pasar, bandingkan dengan tanah sejenis di sekitarnya.</p>
<p>Belum tahu luasnya? Hitung dulu di <a href="{akar}">kalkulator luas tanah</a>.</p></section>"""
    return {"slug": "harga-tanah/", "judul": "Hitung Harga Tanah per Meter, per Tumbak, dan per Are | Tanahku",
            "desk": "Hitung harga total tanah dari harga per meter persegi, per tumbak, per are, atau per hektare, dan sebaliknya. Gratis dan langsung di HP.",
            "jenis": "alat", "alat": alat, "isi": isi}


def h_tentang(akar):
    isi = f"""<section><p>Tanahku membantu menghitung luas tanah dari ukuran meteran dan menerjemahkan satuan daerah seperti tumbak, bata, ru, ubin, bahu, rante, dan borong ke meter persegi.</p>
<p>Hasil hitungan bersifat perkiraan untuk membantu musyawarah, jual beli, atau pembagian tanah. Luas resmi tetap mengikuti pengukuran kantor pertanahan.</p>
<p>Tanahku gratis dan tanpa iklan. Bila bermanfaat, kamu bisa <a href="{SAWERIA}" target="_blank" rel="noopener">mendukung lewat Saweria</a>. Huruf Barlow dipakai dengan lisensi SIL Open Font License.</p></section>"""
    return {"slug": "tentang/", "judul": "Tentang Tanahku", "desk": "Tanahku adalah kalkulator luas tanah dan konversi satuan daerah yang gratis.",
            "jenis": "artikel", "alat": kepala_artikel("Tentang Tanahku", "Kalkulator luas tanah dan satuan daerah yang gratis."), "isi": isi}


def h_privasi(akar):
    isi = """<section><ul>
<li>Semua hitungan berjalan di perangkatmu. Ukuran tanah dan harga tidak dikirim ke server.</li>
<li>Ukuran terakhir dan nilai satuan yang kamu ubah disimpan di penyimpanan peramban perangkatmu agar tidak hilang saat halaman dibuka lagi.</li>
<li>Situs ini dihosting di GitHub Pages, yang dapat mencatat alamat IP pengunjung untuk keamanan layanannya.</li>
<li>Untuk mengetahui jumlah pengunjung dan fitur yang paling sering dipakai, situs ini mencatat statistik anonim lewat GoatCounter tanpa cookie: alamat halaman, situs perujuk, jenis peramban, lebar layar, dan perkiraan negara (alamat IP tidak disimpan). Isian, berkas, dan hasil tidak ikut dikirim. Bila halaman gagal berjalan, pesan galat teknisnya dicatat tanpa isianmu. Kalau kamu menekan tombol suka atau mengirim masukan, pilihan dan tulisanmu disimpan bersama alamat halaman dan jenis perangkat di Google Sheets milik pembuat situs. Nama atau kontak hanya ada bila kamu menulisnya.</li>
</ul></section>"""
    return {"slug": "privasi/", "judul": "Privasi | Tanahku", "desk": "Hitungan Tanahku berjalan di perangkatmu dan tidak dikirim ke server.",
            "jenis": "artikel", "alat": kepala_artikel("Privasi", "Ringkas: hitunganmu tetap di perangkatmu."), "isi": isi}


HALAMAN = [h_beranda, h_konversi] + [h_satuan(*s) for s in SATUAN] + [h_cara, h_harga, h_tentang, h_privasi]


def kaki(akar):
    sat = "".join(f'<li><a href="{akar}{SLUG_SATUAN[i]}">1 {n} berapa m²</a></li>' for i, n, *_ in SATUAN)
    alat = "".join(f'<li><a href="{akar}{s}">{n}</a></li>' for s, n in NAV + [("tentang/", "Tentang"), ("privasi/", "Privasi")])
    sdr = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}: {d[0].lower() + d[1:]}</a></li>' for u, n, d in SAUDARA)
    return f"""
<footer class="kaki"><div class="kaki-dalam">
<div><h2>Satuan</h2><ul>{sat}</ul></div>
<div><h2>Tanahku</h2><ul>{alat}</ul></div>
<div><h2>Alat lain</h2><ul>{sdr}</ul></div>
<div><h2>Dukung</h2><p>Gratis, tanpa iklan, dan hitunganmu tetap di perangkatmu.</p><p><a href="{SAWERIA}" target="_blank" rel="noopener">Dukung di Saweria</a></p></div>
</div><p class="pembuat" style="margin:0;padding:6px 20px 26px;text-align:center;font-size:.92em">Bagian dari <a href="https://urusanku.id/">Urusanku</a>. <span style="white-space:nowrap">Created by <b>Rahmat Ridhatullah</b></span></p></footer>"""


def ld(h, url):
    d = [{"@context": "https://schema.org", "@type": "WebApplication" if h["jenis"] == "alat" else "WebPage", "name": h["judul"].split(" | ")[0].split(": ")[0],
          "url": url, "description": h["desk"], "inLanguage": "id"}]
    if h["jenis"] == "alat":
        d[0].update({"applicationCategory": "UtilitiesApplication", "operatingSystem": "Web, Android, iOS", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "IDR"}, "isAccessibleForFree": True})
    if h["slug"]:
        d.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Tanahku", "item": SITUS},
            {"@type": "ListItem", "position": 2, "name": h["judul"].split(" | ")[0], "item": url}]})
    return json.dumps(d if len(d) > 1 else d[0], ensure_ascii=False)


def halaman(fn):
    akar = "../" * fn("")["slug"].count("/")
    h = fn(akar)
    url = SITUS + h["slug"]
    nav = "".join(f'<a href="{akar}{s}"{" aria-current=\"page\"" if s == h["slug"] else ""}>{n}</a>' for s, n in NAV)
    cfg = json.dumps({"akar": akar, "sw": f"{akar}sw.js"})
    return h["slug"], f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(h["judul"])}</title>
<meta name="description" content="{html.escape(h["desk"])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#2B2419">
<link rel="icon" href="{akar}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{akar}assets/img/ikon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{akar}assets/img/ikon-180.png">
<link rel="manifest" href="{akar}manifest.webmanifest">
<link rel="preload" href="{akar}assets/fonts/barlow-semi-condensed-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{akar}assets/fonts/barlow-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{akar}assets/css/style.css?v={V['css']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tanahku">
<meta property="og:locale" content="id_ID">
<meta property="og:title" content="{html.escape(h["judul"].split(" | ")[0])}">
<meta property="og:description" content="{html.escape(h["desk"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITUS}assets/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld(h, url)}</script>
</head>
<body>
<a class="lewati" href="#isi-utama">Langsung ke isi</a>
<header class="kepala-situs"><a class="merek" href="{akar}">{LOGO}<span>Tanahku</span></a><nav class="navigasi" aria-label="Menu utama">{nav}</nav></header>
<main id="isi-utama">
{h["alat"]}
<div class="isi">
{h["isi"]}
<section><h2>Alat gratis lainnya</h2>{saudara_html()}</section>
</div>
</main>
{kaki(akar)}
<script type="application/json" id="cfg">{cfg}</script>
<script type="module" src="{akar}assets/js/app.js?v={V['app']}"></script>
</body>
</html>
"""


def bangun():
    slugs = []
    for fn in HALAMAN:
        slug, isi = halaman(fn)
        tulis(slug + "index.html", isi)
        slugs.append(slug)
    a = "/tanahku/"
    tulis("404.html", f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Halaman tidak ditemukan | Tanahku</title><meta name="robots" content="noindex"><link rel="icon" href="{a}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{a}assets/css/style.css?v={V['css']}"></head><body><header class="kepala-situs"><a class="merek" href="{a}">{LOGO}<span>Tanahku</span></a></header>
<main class="isi" style="padding-top:56px"><h1>Halaman ini tidak ada</h1><p class="lede">Mungkin tautannya salah ketik atau halamannya sudah dipindah.</p>
<p><a class="tombol tombol-utama" href="{a}">Buka kalkulator luas tanah</a></p></main></body></html>
""")
    tulis("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{SITUS}{s}</loc><lastmod>{HARI_INI}</lastmod></url>\n" for s in slugs) + "</urlset>\n")
    tulis("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITUS}sitemap.xml\n")
    tulis("manifest.webmanifest", json.dumps({
        "name": "Tanahku: hitung luas tanah", "short_name": "Tanahku", "lang": "id",
        "description": "Hitung luas tanah dan konversi tumbak, bata, ru, ubin, hektare.", "start_url": "./", "scope": "./", "display": "standalone",
        "background_color": "#FFFFFF", "theme_color": "#2B2419",
        "icons": [{"src": "assets/img/ikon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "assets/img/ikon-512.png", "sizes": "512x512", "type": "image/png"},
                  {"src": "assets/img/ikon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, ensure_ascii=False, indent=2))
    inti = ["./", f"assets/css/style.css?v={V['css']}", "assets/img/favicon.svg", "manifest.webmanifest"] + [f"assets/js/{n}.js?v={V[n]}" for n in URUT] + \
        [f"assets/fonts/{f}" for f in sorted(os.listdir(os.path.join(AKAR, "assets/fonts")))]
    tulis("sw.js", baca("_src/sw.template.js").replace("__VERSI__", VERSI).replace("__INTI__", json.dumps(inti)))
    print(f"{len(slugs)} halaman, versi {VERSI}")


if __name__ == "__main__":
    bangun()
