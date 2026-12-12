// Bentuk bidang tanah: rumus luas, titik sudut untuk digambar, dan pemeriksaan ukuran.
import { angka } from './satuan.js?v=6d44f0663d';

function heron(a, b, c) {
  const s = (a + b + c) / 2, q = s * (s - a) * (s - b) * (s - c);
  return q > 0 ? Math.sqrt(q) : null;
}
// titik ketiga segitiga di atas/bawah alas (0,0)-(alas,0)
function titikKetiga(alas, kiri, kanan, arah) {
  const x = (kiri * kiri - kanan * kanan + alas * alas) / (2 * alas);
  const y2 = kiri * kiri - x * x;
  return y2 > 0 ? [x, arah * Math.sqrt(y2)] : null;
}

export const BENTUK = {
  persegi: {
    nama: 'Persegi panjang',
    medan: [['p', 'Panjang'], ['l', 'Lebar']],
    contoh: { p: '20', l: '12' },
    hitung(v) {
      if (!(v.p > 0 && v.l > 0)) return { galat: 'Isi panjang dan lebar.' };
      return { luas: v.p * v.l, keliling: 2 * (v.p + v.l), titik: [[0, 0], [v.p, 0], [v.p, v.l], [0, v.l]], label: [v.p, v.l, v.p, v.l] };
    },
  },
  trapesium: {
    nama: 'Trapesium',
    medan: [['a', 'Sisi sejajar depan'], ['b', 'Sisi sejajar belakang'], ['t', 'Jarak kedua sisi sejajar']],
    contoh: { a: '10', b: '14', t: '20' },
    catatan: 'Jarak kedua sisi sejajar diukur tegak lurus, bukan menyusuri sisi miring.',
    hitung(v) {
      if (!(v.a > 0 && v.b > 0 && v.t > 0)) return { galat: 'Isi kedua sisi sejajar dan jaraknya.' };
      const g = (v.b - v.a) / 2;
      return {
        luas: ((v.a + v.b) / 2) * v.t, keliling: null,
        titik: [[0, 0], [v.b, 0], [v.b - g, v.t], [g, v.t]], label: [v.b, null, v.a, null], tinggi: v.t,
      };
    },
  },
  segitiga: {
    nama: 'Segitiga',
    medan: [['a', 'Sisi pertama'], ['b', 'Sisi kedua'], ['c', 'Sisi ketiga']],
    contoh: { a: '15', b: '18', c: '20' },
    catatan: 'Cukup ukur ketiga sisinya. Luas dihitung dengan rumus Heron.',
    hitung(v) {
      if (!(v.a > 0 && v.b > 0 && v.c > 0)) return { galat: 'Isi ketiga sisi segitiga.' };
      const L = heron(v.a, v.b, v.c);
      if (!L) return { galat: 'Ketiga sisi itu tidak bisa membentuk segitiga. Sisi terpanjang harus lebih pendek dari jumlah dua sisi lainnya.' };
      const C = titikKetiga(v.a, v.c, v.b, 1);
      return { luas: L, keliling: v.a + v.b + v.c, titik: [[0, 0], [v.a, 0], C], label: [v.a, v.b, v.c] };
    },
  },
  segiempat: {
    nama: 'Segi empat tidak beraturan',
    medan: [['ab', 'Sisi AB'], ['bc', 'Sisi BC'], ['cd', 'Sisi CD'], ['da', 'Sisi DA'], ['ac', 'Diagonal AC']],
    contoh: { ab: '18', bc: '22', cd: '19', da: '24', ac: '30' },
    catatan: 'Ukur keempat sisi dan satu diagonal dari sudut A ke sudut C. Diagonal membagi tanah menjadi dua segitiga yang luasnya dijumlahkan.',
    hitung(v) {
      if (!(v.ab > 0 && v.bc > 0 && v.cd > 0 && v.da > 0 && v.ac > 0)) return { galat: 'Isi keempat sisi dan diagonal AC.' };
      const L1 = heron(v.ab, v.bc, v.ac), L2 = heron(v.cd, v.da, v.ac);
      if (!L1) return { galat: 'Sisi AB, BC, dan diagonal AC tidak bisa membentuk segitiga. Periksa lagi ukurannya.' };
      if (!L2) return { galat: 'Sisi CD, DA, dan diagonal AC tidak bisa membentuk segitiga. Periksa lagi ukurannya.' };
      const B = titikKetiga(v.ac, v.ab, v.bc, 1), D = titikKetiga(v.ac, v.da, v.cd, -1);
      return {
        luas: L1 + L2, keliling: v.ab + v.bc + v.cd + v.da, titik: [[0, 0], B, [v.ac, 0], D], label: [v.ab, v.bc, v.cd, v.da],
        diagonal: [0, 2, v.ac], huruf: ['A', 'B', 'C', 'D'],
      };
    },
  },
  koordinat: {
    nama: 'Banyak sudut',
    medan: [],
    contoh: { titik: '0 0\n25 0\n28 14\n12 22\n0 15' },
    catatan: 'Tulis koordinat setiap sudut dalam meter, satu sudut per baris, berurutan mengelilingi tanah. Misalnya dari denah atau hasil ukur dengan meteran dari satu titik acuan.',
    hitung(v) {
      const t = bacaTitik(v.titik);
      if (t.length < 3) return { galat: 'Tulis paling sedikit tiga sudut, satu per baris, misalnya 0 0 lalu 20 0 lalu 20 15.' };
      let a = 0, k = 0;
      for (let i = 0; i < t.length; i++) {
        const [x1, y1] = t[i], [x2, y2] = t[(i + 1) % t.length];
        a += x1 * y2 - x2 * y1;
        k += Math.hypot(x2 - x1, y2 - y1);
      }
      if (silang(t)) return { galat: 'Garis batas saling berpotongan. Urutkan sudut mengelilingi tanah, searah atau berlawanan arah jarum jam.' };
      const L = Math.abs(a) / 2;
      if (!(L > 0)) return { galat: 'Luasnya nol. Periksa lagi koordinatnya.' };
      return { luas: L, keliling: k, titik: t, label: t.map((p, i) => Math.hypot(t[(i + 1) % t.length][0] - p[0], t[(i + 1) % t.length][1] - p[1])) };
    },
  },
};

export function bacaTitik(teks) {
  return String(teks || '').split('\n').map((l) => l.trim()).filter(Boolean).map((l) => {
    const m = l.replace(/;/g, ' ').match(/-?\d+(?:[.,]\d+)?/g) || [];
    return m.length >= 2 ? [Number(m[0].replace(',', '.')), Number(m[1].replace(',', '.'))] : null;
  }).filter(Boolean);
}
function silang(t) {
  const n = t.length;
  const ccw = (a, b, c) => (c[1] - a[1]) * (b[0] - a[0]) - (b[1] - a[1]) * (c[0] - a[0]);
  const potong = (p1, p2, p3, p4) => ccw(p1, p3, p4) * ccw(p2, p3, p4) < 0 && ccw(p1, p2, p3) * ccw(p1, p2, p4) < 0;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    if (Math.abs(i - j) <= 1 || (i === 0 && j === n - 1)) continue;
    if (potong(t[i], t[(i + 1) % n], t[j], t[(j + 1) % n])) return true;
  }
  return false;
}

// Gambar bidang: lahan hijau, patok merah di sudut, label sisi bergaya meteran.
export function gambar(h, opsi = {}) {
  const W = opsi.w || 640, H = opsi.h || 440, pad = 58;
  if (!h || !h.titik) return `<svg viewBox="0 0 ${W} ${H}" class="lahan-svg" aria-hidden="true"></svg>`;
  const xs = h.titik.map((p) => p[0]), ys = h.titik.map((p) => p[1]);
  const minX = Math.min(...xs), maxX = Math.max(...xs), minY = Math.min(...ys), maxY = Math.max(...ys);
  const k = Math.min((W - 2 * pad) / Math.max(1e-9, maxX - minX), (H - 2 * pad) / Math.max(1e-9, maxY - minY));
  const ox = (W - (maxX - minX) * k) / 2, oy = (H - (maxY - minY) * k) / 2;
  const P = h.titik.map(([x, y]) => [ox + (x - minX) * k, H - (oy + (y - minY) * k)]);
  const n = P.length;
  let cx = 0, cy = 0;
  P.forEach(([x, y]) => { cx += x; cy += y; });
  cx /= n; cy /= n;
  const o = [];
  o.push(`<svg viewBox="0 0 ${W} ${H}" class="lahan-svg" role="img" aria-label="Gambar bidang tanah, luas ${angka(h.luas)} meter persegi">`);
  o.push(`<polygon points="${P.map((p) => p.map((v) => v.toFixed(1)).join(',')).join(' ')}" class="bidang"/>`);
  let lx = cx, ly = cy;
  if (h.diagonal) {
    const [i, j, pj] = h.diagonal, a = P[i], b = P[j];
    o.push(`<line x1="${a[0].toFixed(1)}" y1="${a[1].toFixed(1)}" x2="${b[0].toFixed(1)}" y2="${b[1].toFixed(1)}" class="diagonal"/>`);
    o.push(pita(a[0] + (b[0] - a[0]) * 0.28, a[1] + (b[1] - a[1]) * 0.28, a, b, angka(pj) + ' m', false, cx, cy, true));
    // label luas di titik berat segitiga yang lebih besar, supaya tidak menimpa diagonal
    const lain = P.filter((_, k) => k !== i && k !== j);
    const luasSeg = (q) => Math.abs((b[0] - a[0]) * (q[1] - a[1]) - (q[0] - a[0]) * (b[1] - a[1]));
    const q = lain.reduce((m, t) => (luasSeg(t) > luasSeg(m) ? t : m), lain[0]);
    lx = (a[0] + b[0] + q[0]) / 3; ly = (a[1] + b[1] + q[1]) / 3;
  }
  if (h.tinggi) {
    const x = Math.min(P[0][0], P[3][0]) - 30, y1 = P[3][1], y2 = P[0][1];
    o.push(`<path d="M${(x - 6).toFixed(1)} ${y1.toFixed(1)}h12M${(x - 6).toFixed(1)} ${y2.toFixed(1)}h12" class="diagonal" style="stroke-dasharray:none"/>`);
    o.push(`<line x1="${x.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x.toFixed(1)}" y2="${y2.toFixed(1)}" class="diagonal"/>`);
    o.push(pita(x, (y1 + y2) / 2, [x, y2], [x, y1], angka(h.tinggi) + ' m', false, cx, cy, true));
  }
  P.forEach((a, i) => {
    const b = P[(i + 1) % n], lab = h.label && h.label[i];
    if (lab == null) return;
    o.push(pita((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a, b, angka(lab) + ' m', true, cx, cy));
  });
  P.forEach(([x, y], i) => {
    o.push(`<g class="patok"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="6.5"/><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="2.2" class="patok-dalam"/></g>`);
    if (h.huruf) {
      const dx = x - cx, dy = y - cy, d = Math.hypot(dx, dy) || 1;
      o.push(`<text x="${(x + (dx / d) * 20).toFixed(1)}" y="${(y + (dy / d) * 20 + 5).toFixed(1)}" class="huruf-sudut">${h.huruf[i]}</text>`);
    }
  });
  o.push(`<text x="${lx.toFixed(1)}" y="${(ly + 8).toFixed(1)}" class="luas-label">${angka(h.luas)} m²</text>`);
  o.push('</svg>');
  return o.join('');
}

// label ukuran sisi bergaya pita meteran, diletakkan di luar bidang
function pita(mx, my, a, b, teks, luar, cx, cy, dalam) {
  let ang = (Math.atan2(b[1] - a[1], b[0] - a[0]) * 180) / Math.PI;
  if (ang > 90) ang -= 180;
  if (ang < -90) ang += 180;
  const nx = -(b[1] - a[1]), ny = b[0] - a[0], nl = Math.hypot(nx, ny) || 1;
  let ux = nx / nl, uy = ny / nl;
  if ((mx + ux - cx) ** 2 + (my + uy - cy) ** 2 < (mx - cx) ** 2 + (my - cy) ** 2) { ux = -ux; uy = -uy; }
  const geser = dalam ? 0 : luar ? 20 : -20;
  const x = mx + ux * geser, y = my + uy * geser;
  const w = teks.length * 8.2 + 14;
  return `<g class="pita" transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${ang.toFixed(1)})"><rect x="${(-w / 2).toFixed(1)}" y="-11" width="${w.toFixed(1)}" height="22" rx="3"/>` +
    `<path d="M${(-w / 2 + 4).toFixed(1)} -11v5M${(-w / 2 + 8).toFixed(1)} -11v3M${(w / 2 - 8).toFixed(1)} -11v3M${(w / 2 - 4).toFixed(1)} -11v5" class="strip"/><text y="5">${teks}</text></g>`;
}
