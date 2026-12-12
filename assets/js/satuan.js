// Satuan luas tanah: baku dan daerah. Nilai satuan daerah berbeda-beda, jadi bisa diubah pengguna.
export const SATUAN = [
  { id: 'm2', nama: 'meter persegi', pendek: 'm²', m2: 1 },
  { id: 'are', nama: 'are', pendek: 'are', m2: 100 },
  { id: 'ha', nama: 'hektare', pendek: 'ha', m2: 10000 },
  { id: 'tumbak', nama: 'tumbak', pendek: 'tumbak', m2: 14, daerah: 'Jawa Barat dan Banten', lokal: true, varian: 14.0625 },
  { id: 'bata', nama: 'bata', pendek: 'bata', m2: 14, daerah: 'Jawa Barat dan Jakarta', lokal: true },
  { id: 'ru', nama: 'ru', pendek: 'ru', m2: 14, daerah: 'Jawa Tengah dan Jawa Timur', lokal: true, varian: 14.1 },
  { id: 'ubin', nama: 'ubin', pendek: 'ubin', m2: 14, daerah: 'Jawa Tengah dan Yogyakarta', lokal: true, varian: 14.0625 },
  { id: 'sangga', nama: 'sangga', pendek: 'sangga', m2: 70, daerah: 'Jawa (5 ru)', lokal: true },
  { id: 'rakit', nama: 'rakit', pendek: 'rakit', m2: 1000, daerah: 'pantai utara Jawa', lokal: true },
  { id: 'bahu', nama: 'bahu atau bau', pendek: 'bahu', m2: 7096.5, daerah: 'Jawa dan sebagian Kalimantan', lokal: true },
  { id: 'rante', nama: 'rante', pendek: 'rante', m2: 400, daerah: 'Sumatera Utara', lokal: true },
  { id: 'rantai', nama: 'rantai', pendek: 'rantai', m2: 404.69, daerah: 'perkebunan di Sumatera', lokal: true },
  { id: 'borong', nama: 'borong', pendek: 'borong', m2: 10000 / 6, daerah: 'Kalimantan Barat', lokal: true },
  { id: 'anggar', nama: 'anggar', pendek: 'anggar', m2: 10000 / 33, daerah: 'Kalimantan Barat', lokal: true },
  { id: 'km2', nama: 'kilometer persegi', pendek: 'km²', m2: 1e6 },
];
const KUNCI = 'tanahku:satuan';
let ubahan = {};
try { ubahan = JSON.parse(localStorage.getItem(KUNCI) || '{}') || {}; } catch (e) { ubahan = {}; }

export function nilai(id) {
  const s = SATUAN.find((x) => x.id === id);
  if (!s) return NaN;
  const u = Number(ubahan[id]);
  return s.lokal && u > 0 ? u : s.m2;
}
export function diubah(id) { return Number(ubahan[id]) > 0; }
export function setelNilai(id, m2) {
  if (m2 > 0) ubahan[id] = m2; else delete ubahan[id];
  try { localStorage.setItem(KUNCI, JSON.stringify(ubahan)); } catch (e) { /* abaikan */ }
}
export function satuan(id) { return SATUAN.find((x) => x.id === id); }
export function konversi(jumlah, dari, ke) { return (jumlah * nilai(dari)) / nilai(ke); }

// angka gaya Indonesia: 1.234,5
export function angka(n, maksDesimal = 2) {
  if (n == null || !Number.isFinite(n)) return '';
  const neg = n < 0;
  n = Math.abs(n);
  let d = maksDesimal;
  if (n !== 0 && n < 1) d = Math.max(d, Math.min(6, Math.ceil(-Math.log10(n)) + 2));
  const s = n.toFixed(d).replace(/\.?0+$/, '');
  const [b, k] = s.split('.');
  return (neg ? '-' : '') + b.replace(/\B(?=(\d{3})+(?!\d))/g, '.') + (k ? ',' + k : '');
}
export function rupiah(n) {
  if (n == null || !Number.isFinite(n)) return '';
  return 'Rp' + Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
}
// baca "12,5" atau "12.5" atau "1.250,5"
export function baca(t) {
  let s = String(t == null ? '' : t).trim().replace(/\s/g, '').replace(/^rp\.?/i, '');
  if (!s) return null;
  const titik = (s.match(/\./g) || []).length, koma = (s.match(/,/g) || []).length;
  if (koma > 1) return null;
  if (koma === 1) s = s.replace(/\./g, '').replace(',', '.');
  else if (titik > 1) s = s.replace(/\./g, '');
  else if (titik === 1 && /^\d{1,3}\.\d{3}$/.test(s)) s = s.replace('.', '');
  if (!/^-?\d*\.?\d+$/.test(s)) return null;
  const v = Number(s);
  return Number.isFinite(v) ? v : null;
}
// baca uang: titik selalu pemisah ribuan
export function bacaUang(t) {
  let s = String(t == null ? '' : t).trim().toLowerCase().replace(/\s/g, '').replace(/^rp\.?/, '').replace(/,-$/, '');
  if (!s) return null;
  let kali = 1;
  const m = s.match(/(rb|ribu|jt|juta|m|miliar|milyar)$/);
  if (m) { kali = { rb: 1e3, ribu: 1e3, jt: 1e6, juta: 1e6, m: 1e9, miliar: 1e9, milyar: 1e9 }[m[1]]; s = s.slice(0, m.index); }
  if ((s.match(/,/g) || []).length === 1) s = s.replace(/\./g, '').replace(',', '.');
  else s = s.replace(/\./g, '');
  if (!/^\d*\.?\d+$/.test(s)) return null;
  return Number(s) * kali;
}
