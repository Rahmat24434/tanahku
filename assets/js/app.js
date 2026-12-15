// Tanahku: kalkulator luas tanah, konversi satuan, dan harga tanah. Semua dihitung di perangkat.
import { SATUAN, nilai, diubah, setelNilai, satuan, konversi, angka, rupiah, baca, bacaUang } from './satuan.js?v=6d44f0663d';
import { BENTUK, gambar } from './bidang.js?v=dbfeac2f87';

const $ = (s, r = document) => r.querySelector(s);
const cfg = JSON.parse(($('#cfg') || { textContent: '{}' }).textContent);
const RINGKAS = ['are', 'ha', 'tumbak', 'bata', 'ru', 'ubin', 'bahu', 'rante', 'borong'];
const pendengar = new Set(); // dipanggil saat nilai satuan diubah
function simpan(k, v) { try { localStorage.setItem('tanahku:' + k, JSON.stringify(v)); } catch (e) { /* abaikan */ } }
function muat(k, cad) { try { const v = JSON.parse(localStorage.getItem('tanahku:' + k)); return v == null ? cad : v; } catch (e) { return cad; } }
function opsiSatuan(pilih, termasukTotal) {
  return SATUAN.map((s) => `<option value="${s.id}"${s.id === pilih ? ' selected' : ''}>${s.nama}${s.lokal ? ' (' + s.daerah + ')' : ''}</option>`).join('') +
    (termasukTotal ? '<option value="total">harga total</option>' : '');
}

// ---------------------------------------------------------------- kalkulator luas
function kalkulator(root) {
  let bentuk = muat('bentuk', 'persegi');
  if (!BENTUK[bentuk]) bentuk = 'persegi';
  const nilaiBentuk = muat('nilai', {});
  const pilihan = root.querySelector('.bentuk-pilih');
  const isian = root.querySelector('.isian');
  const hasil = root.querySelector('.hasil');
  const lahan = root.querySelector('.lahan');
  const catatan = root.querySelector('.catatan-bentuk');
  let terakhir = null;

  pilihan.querySelectorAll('input[name=bentuk]').forEach((r) => {
    r.checked = r.value === bentuk;
    r.addEventListener('change', () => { bentuk = r.value; simpan('bentuk', bentuk); buatIsian(); hitung(); });
  });

  function v() { return nilaiBentuk[bentuk] || (nilaiBentuk[bentuk] = { ...BENTUK[bentuk].contoh }); }
  function buatIsian() {
    const B = BENTUK[bentuk], val = v();
    catatan.textContent = B.catatan || '';
    catatan.hidden = !B.catatan;
    if (bentuk === 'koordinat') {
      isian.innerHTML = `<div class="medan"><label for="i-titik">Koordinat sudut (x y, dalam meter)</label><textarea id="i-titik" rows="6" spellcheck="false">${val.titik || ''}</textarea></div>`;
    } else {
      isian.innerHTML = B.medan.map(([id, label]) => `<div class="medan medan-ukur"><label for="i-${id}">${label}</label><div class="dengan-satuan"><input id="i-${id}" type="text" inputmode="decimal" autocomplete="off" value="${val[id] || ''}"><span>m</span></div></div>`).join('');
    }
    isian.querySelectorAll('input, textarea').forEach((el) => el.addEventListener('input', () => {
      v()[el.id.slice(2)] = el.value;
      simpan('nilai', nilaiBentuk);
      hitung();
    }));
  }
  function hitung() {
    const raw = v(), angkaV = {};
    for (const [k, x] of Object.entries(raw)) angkaV[k] = k === 'titik' ? x : baca(x);
    const h = BENTUK[bentuk].hitung(angkaV);
    terakhir = h && !h.galat ? h : null;
    const sempit = lahan.clientWidth > 0 && lahan.clientWidth < 520;
    lahan.innerHTML = gambar(terakhir, sempit ? { w: 420, h: 340 } : {});
    if (!terakhir) {
      hasil.innerHTML = `<p class="galat" role="alert">${h ? h.galat : ''}</p>`;
      document.dispatchEvent(new CustomEvent('luas', { detail: null }));
      return;
    }
    const L = terakhir.luas;
    hasil.innerHTML = `<p class="luas-besar"><span class="angka-besar">${angka(L)}</span> <span class="satuan-besar">m²</span></p>` +
      (terakhir.keliling ? `<p class="keliling">Keliling ${angka(terakhir.keliling)} m</p>` : '') +
      `<dl class="ringkas">${RINGKAS.map((id) => `<div><dt>${satuan(id).nama.split(' atau ')[0]}</dt><dd>${angka(L / nilai(id), 3)}</dd></div>`).join('')}</dl>` +
      `<p class="kecil">Satuan daerah memakai nilai yang paling umum, misalnya 1 tumbak = ${angka(nilai('tumbak'), 4)} m². Bila di daerahmu berbeda, ubah di <a href="${cfg.akar}konversi-satuan-luas-tanah/">konversi satuan</a>.</p>`;
    document.dispatchEvent(new CustomEvent('luas', { detail: L }));
  }
  pendengar.add(hitung);
  buatIsian();
  hitung();
}

// ---------------------------------------------------------------- harga tanah
function harga(root) {
  const inLuas = root.querySelector('#h-luas'), selLuas = root.querySelector('#h-satuan-luas');
  const inHarga = root.querySelector('#h-harga'), selBasis = root.querySelector('#h-basis');
  const out = root.querySelector('.hasil-harga');
  const ikut = root.dataset.ikut === 'kalkulator';
  let luasKalk = null;
  const s = muat('harga', { harga: '1.500.000', basis: 'm2', luas: '240', satuanLuas: 'm2' });
  if (selBasis) selBasis.innerHTML = opsiSatuan(s.basis, true);
  if (selLuas) selLuas.innerHTML = opsiSatuan(s.satuanLuas);
  if (inHarga) inHarga.value = s.harga;
  if (inLuas) inLuas.value = s.luas;
  function hitung() {
    const luasM2 = ikut ? luasKalk : (baca(inLuas.value) || 0) * nilai(selLuas.value);
    const hg = bacaUang(inHarga.value);
    simpan('harga', { harga: inHarga.value, basis: selBasis.value, luas: inLuas ? inLuas.value : s.luas, satuanLuas: selLuas ? selLuas.value : s.satuanLuas });
    if (!(luasM2 > 0) || hg == null) { out.innerHTML = '<p class="kecil">Isi luas dan harga untuk melihat perhitungannya.</p>'; return; }
    const total = selBasis.value === 'total' ? hg : hg * (luasM2 / nilai(selBasis.value));
    const perM2 = total / luasM2;
    const baris = [['Harga total', rupiah(total)], ['Per meter persegi', rupiah(perM2)]];
    ['tumbak', 'are', 'ha'].forEach((id) => baris.push(['Per ' + satuan(id).nama, rupiah(perM2 * nilai(id))]));
    out.innerHTML = `<dl class="daftar-harga">${baris.map(([k, x], i) => `<div${i === 0 ? ' class="utama"' : ''}><dt>${k}</dt><dd>${x}</dd></div>`).join('')}</dl>`;
  }
  [inLuas, selLuas, inHarga, selBasis].forEach((el) => el && el.addEventListener('input', hitung));
  if (ikut) document.addEventListener('luas', (e) => { luasKalk = e.detail; hitung(); });
  pendengar.add(hitung);
  hitung();
}

// ---------------------------------------------------------------- konversi satuan
function konversiUI(root) {
  const awal = root.dataset.dari || 'm2';
  const inJ = root.querySelector('#k-jumlah'), sel = root.querySelector('#k-satuan'), tabel = root.querySelector('.tabel-konversi tbody');
  const ubah = root.querySelector('.ubah-satuan');
  sel.innerHTML = opsiSatuan(awal);
  if (!inJ.value) inJ.value = '1';
  function hitung() {
    const j = baca(inJ.value), dari = sel.value;
    tabel.innerHTML = SATUAN.filter((s) => s.id !== dari).map((s) => `<tr${s.id === 'm2' ? ' class="sorot"' : ''}><td>${s.nama}${s.lokal ? `<span class="daerah">${s.daerah}</span>` : ''}</td><td class="angka">${j == null ? '' : angka(konversi(j, dari, s.id), 4)}</td></tr>`).join('');
  }
  function buatUbah() {
    if (!ubah) return;
    ubah.innerHTML = SATUAN.filter((s) => s.lokal).map((s) => `<div class="medan medan-ukur"><label for="u-${s.id}">1 ${s.nama}</label><div class="dengan-satuan"><input id="u-${s.id}" type="text" inputmode="decimal" value="${angka(nilai(s.id), 4)}"><span>m²</span></div>${s.varian ? `<button type="button" class="tombol-teks" data-varian="${s.id}">Pakai ${angka(s.varian, 4)}</button>` : ''}${diubah(s.id) ? `<button type="button" class="tombol-teks" data-asal="${s.id}">Kembalikan ${angka(s.m2, 4)}</button>` : ''}</div>`).join('');
    ubah.querySelectorAll('input').forEach((el) => el.addEventListener('change', () => {
      const id = el.id.slice(2), x = baca(el.value), asal = satuan(id).m2;
      setelNilai(id, x > 0 && Math.abs(x - asal) > 1e-9 ? x : 0);
      segarkan();
    }));
    ubah.querySelectorAll('[data-varian]').forEach((b) => b.addEventListener('click', () => { setelNilai(b.dataset.varian, satuan(b.dataset.varian).varian); segarkan(); }));
    ubah.querySelectorAll('[data-asal]').forEach((b) => b.addEventListener('click', () => { setelNilai(b.dataset.asal, 0); segarkan(); }));
  }
  function segarkan() { buatUbah(); pendengar.forEach((f) => f()); }
  inJ.addEventListener('input', hitung);
  sel.addEventListener('change', hitung);
  pendengar.add(hitung);
  buatUbah();
  hitung();
}

const k = $('#kalkulator'); if (k) kalkulator(k);
document.querySelectorAll('[data-harga]').forEach(harga);
const kv = $('#konversi'); if (kv) konversiUI(kv);
// tabel satuan di halaman satuan mengikuti nilai yang diubah pengguna
document.querySelectorAll('[data-tabel-satuan]').forEach((t) => {
  const id = t.dataset.tabelSatuan;
  const isi = () => t.querySelectorAll('[data-jumlah]').forEach((td) => { td.textContent = angka(Number(td.dataset.jumlah) * nilai(id), 4) + ' m²'; });
  pendengar.add(isi);
  isi();
});
if ('serviceWorker' in navigator && cfg.sw) navigator.serviceWorker.register(cfg.sw).catch(() => {});

// Statistik kunjungan anonim (GoatCounter, tanpa cookie, tanpa isian). Kodenya: /alatku/assets/stat.js
;(function () { try { if (location.hostname === 'rahmat24434.github.io' && !window.__rStatMuat) { window.__rStatMuat = 1; var s = document.createElement('script'); s.src = '/alatku/assets/stat.js?v=1'; s.async = true; (document.head || document.documentElement).appendChild(s); } } catch (e) { /* abaikan */ } })();
