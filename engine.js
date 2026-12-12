/* Engine panduan web Regi. Isi diambil dari window.KONTEN (konten.js). */
{
  const K = window.KONTEN;
  const $ = (s, el = document) => el.querySelector(s);
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const simpan = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* tanpa storage */ } },
  };
  const KUNCI = "panduan-" + (K.kode || "x");
  let selesai = new Set(simpan.get(KUNCI + "-selesai", []));
  let sep = simpan.get(KUNCI + "-sep", ",");
  let modeRumus = simpan.get(KUNCI + "-rumus", false);

  // daftar langkah datar
  const LANGKAH = [];
  K.babak.forEach((b, bi) => b.langkah.forEach((l, li) => LANGKAH.push(Object.assign(l, { babak: b, no: b.nomor ? b.nomor + "." + (li + 1) : "" }))));
  const cari = (id) => LANGKAH.find((l) => l.id === id) || LANGKAH[0];

  // format angka gaya Indonesia
  const angka = (x, d = 3) => (x < 0 ? "−" : "") + Math.abs(x).toFixed(d).replace(".", ",");
  const persen = (x, d = 3) => angka(x * 100, d) + "%";
  window.FMT = { angka, persen };

  // ---------- render blok ----------
  function fmtRumus(f) { return sep === ";" ? f.replace(/,/g, ";") : f; }

  function blokSheet(b) {
    const id = "s" + Math.random().toString(36).slice(2, 8);
    const kol = b.kol;
    let h = `<div class="buku" id="${id}">`;
    if (b.judul) h += `<div class="lbl" style="margin:10px 0 0">${b.judul}</div>`;
    h += `<div class="bar-f"><div class="nm">&nbsp;</div><div class="fx">fx</div><div class="rm"></div></div><div class="ket-sel"></div>`;
    h += `<div class="grid"><table><thead><tr><th class="rn"></th>${kol.map((c) => `<th>${c}</th>`).join("")}</tr></thead><tbody>`;
    b.baris.forEach((r) => {
      if (r === "gap" || r[0] === "gap") {
        h += `<tr class="celah"><th class="rn">⋮</th>${kol.map(() => `<td>⋮</td>`).join("")}</tr>`;
        return;
      }
      h += `<tr><th class="rn">${r[0]}</th>`;
      kol.forEach((c, i) => {
        let s = r[i + 1];
        if (s === undefined || s === null || s === "") { h += "<td></td>"; return; }
        if (typeof s !== "object") s = { v: s };
        const teks = typeof s.v === "string" && !/^[−\-]?[\d.,]+%?$/.test(s.v);
        const kls = [s.f ? "f" : "", s.b ? "b" : "", s.hl ? "hl" : "", s.d ? "tarik" : "", teks || s.tx ? "tx" : ""].join(" ");
        const isi = s.v === undefined ? "" : s.v;
        h += `<td class="${kls}" data-a="${c}${r[0]}" ${s.f ? `data-f="${esc(s.f)}"` : ""} ${s.k ? `data-k="${esc(s.k)}"` : ""} data-v="${esc(isi)}">${esc(modeRumus && s.f ? fmtRumus(s.f) : isi)}</td>`;
      });
      h += "</tr>";
    });
    h += "</tbody></table></div>";
    if (b.tabs) h += `<div class="tab-sheet">${b.tabs.map((t) => `<span class="${t === b.aktif ? "aktif" : ""}">${esc(t)}</span>`).join("")}</div>`;
    if (b.cat) h += `<div class="cat">${b.cat}</div>`;
    return h + "</div>";
  }

  function blokDialog(b) {
    let n = 0;
    const alasan = [];
    let h = `<div class="dialog"><div class="jd"><span>${esc(b.judul)}</span><span>?  ✕</span></div>`;
    if (b.path) h += `<div class="path">Dibuka lewat <code>${esc(b.path)}</code></div>`;
    h += `<div class="bd">`;
    b.baris.forEach((r) => {
      if (r.seksi) { h += `<div class="seksi">${esc(r.seksi)}</div>`; return; }
      let nm = "";
      if (r.a) { n++; nm = `<span class="nmr">${n}</span>`; alasan.push(r.a); }
      let isi;
      if (r.cek !== undefined) isi = `<span class="cek"><i class="${r.cek ? "on" : ""}">${r.cek ? "✓" : ""}</i>${esc(r.l)}</span>`;
      else if (r.radio) isi = `<span class="cek">${r.radio.map((o) => `<i class="radio ${o === r.v ? "on" : ""}">${o === r.v ? "•" : ""}</i>${esc(o)}`).join("&nbsp;&nbsp;")}</span>`;
      else if (r.daftar) isi = `<div class="daftar">${r.daftar.map((x) => `<div>${esc(fmtRumus(x))}</div>`).join("")}</div>`;
      else isi = `<div class="kotak">${esc(r.v)}</div>`;
      const label = r.cek !== undefined ? "" : esc(r.l);
      h += `<div class="br">${nm || "<span></span>"}<span>${label}</span>${isi}</div>`;
    });
    h += `</div><div class="tombol">${(b.tombol || ["OK", "Cancel"]).map((t, i) => `<span class="${i === 0 ? "utama" : ""}">${esc(t)}</span>`).join("")}</div></div>`;
    if (alasan.length) h += `<ol class="alasan">${alasan.map((a, i) => `<li><span class="nmr" style="width:22px;height:22px;border-radius:50%;background:var(--hl);display:grid;place-items:center;font:600 12.5px Golos Text">${i + 1}</span><span>${a}</span></li>`).join("")}</ol>`;
    return h;
  }

  function blokTabel(b) {
    const kiri = new Set(b.kiri || []);
    let h = b.judul ? `<div class="lbl">${b.judul}</div>` : "";
    h += `<div class="gulir"><table class="t ${b.kelas || ""}"><thead><tr>${b.head.map((x) => `<th>${x}</th>`).join("")}</tr></thead><tbody>`;
    b.rows.forEach((r, i) => {
      h += `<tr class="${(b.sorot || []).includes(i) ? "sorot" : ""}">${r.map((c, j) => `<td class="${kiri.has(j) ? "kiri" : ""}" data-l="${esc(String(b.head[j]).replace(/<[^>]+>/g, ""))}">${c}</td>`).join("")}</tr>`;
    });
    return h + "</tbody></table></div>";
  }

  function blokUji(b) {
    let h = `<div class="kartu">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="uji-grid">`;
    b.baris.forEach(([k, v]) => { h += `<div class="k">${k}</div><div class="v">${v}</div>`; });
    return h + "</div></div>";
  }

  function blokLatihan(b) {
    let h = `<div class="kartu"><div class="jdl">${b.judul || "Coba dulu"}</div>`;
    b.soal.forEach((s, i) => {
      h += `<div class="soal" data-k="${s.k}" data-tol="${s.tol || 0.001}" data-jw="${esc(s.jw || "")}"><div class="j">${i + 1}. ${s.q}</div>
        <div class="baris"><input inputmode="decimal" aria-label="Jawaban soal ${i + 1}" placeholder="jawaban${s.unit ? " (" + s.unit + ")" : ""}"><button class="tbl alt" data-cek>Cek</button></div><div class="hasil-cek" aria-live="polite"></div></div>`;
    });
    return h + "</div>";
  }

  function blokRumus(b) {
    let h = `<div class="kartu">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="rumus">\\[${b.tex}\\]</div>`;
    if (b.ket) h += `<div class="lbl" style="margin-top:6px">Keterangan</div><ul class="ket">${b.ket.map(([s, a]) => `<li>\\(${s}\\) = ${a}</li>`).join("")}</ul>`;
    return h + "</div>";
  }


  // ---------- blok salin data, unduh, ROC ----------
  const SALIN = {};
  function blokSalin(b) {
    SALIN[b.id] = b;
    const tampil = b.tampil || 8;
    let h = `<div class="kartu salin-k">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}`;
    if (b.ket) h += `<div class="j">${b.ket}</div>`;
    h += `<div class="salin-tbl"><button class="tbl" data-salin="${b.id}">Salin ${b.rows.length} baris (dengan header)</button><span class="salin-st" aria-live="polite"></span></div>`;
    h += `<div class="gulir"><table class="t"><thead><tr>${b.head.map((x) => `<th>${esc(x)}</th>`).join("")}</tr></thead><tbody>`;
    b.rows.slice(0, tampil).forEach((r) => { h += `<tr>${r.map((c) => `<td>${esc(c)}</td>`).join("")}</tr>`; });
    if (b.rows.length > tampil) h += `<tr class="celah-t"><td colspan="${b.head.length}">⋮ ${b.rows.length - tampil} baris lain ikut tersalin</td></tr>`;
    return h + "</tbody></table></div></div>";
  }
  function salinTeks(t, st) {
    const ok = () => { st.textContent = "Tersalin. Tempel di Data View SPSS atau sel Excel."; };
    const cadang = () => { const ta = document.createElement("textarea"); ta.value = t; document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); ok(); } catch (e) { st.textContent = "Gagal menyalin, blok manual tabelnya."; } ta.remove(); };
    try { navigator.clipboard.writeText(t).then(ok, cadang); } catch (e) { cadang(); }
  }
  function blokUnduh(b) {
    return `<div class="kartu unduh-k">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}${b.html || ""}<div class="tengah-b"><a class="tbl" href="${b.href}" download data-unduh="${esc(b.nama || "file.xlsx")}">${esc(b.label)}</a></div><div class="salin-st tengah-b" aria-live="polite"></div></div>`;
  }
  const WARNA = ["var(--k1)", "var(--k2)", "var(--k3)", "var(--ink)", "var(--k4)"];
  function blokRoc(b) {
    const W = 420, Hh = 380, L = 52, T = 18, Wp = W - L - 18, Hp = Hh - T - 50;
    const X = (v) => L + v * Wp, Y = (v) => T + (1 - v) * Hp;
    let s = `<svg viewBox="0 0 ${W} ${Hh}" role="img" aria-label="${esc(b.judul || "Kurva ROC")}" class="roc-svg">`;
    for (let g = 0; g <= 5; g++) { const v = g / 5; s += `<line x1="${X(0)}" x2="${X(1)}" y1="${Y(v)}" y2="${Y(v)}" class="gr"/><line y1="${Y(0)}" y2="${Y(1)}" x1="${X(v)}" x2="${X(v)}" class="gr"/><text x="${L - 8}" y="${Y(v) + 4}" text-anchor="end" class="ax">${angka(v, 1)}</text><text x="${X(v)}" y="${Y(0) + 18}" text-anchor="middle" class="ax">${angka(v, 1)}</text>`; }
    s += `<line x1="${X(0)}" y1="${Y(0)}" x2="${X(1)}" y2="${Y(1)}" class="diag"/>`;
    s += `<text x="${X(0.5)}" y="${Hh - 6}" text-anchor="middle" class="axt">FPR (1 − specificity)</text><text transform="translate(14 ${Y(0.5)}) rotate(-90)" text-anchor="middle" class="axt">TPR (recall)</text>`;
    b.seri.forEach((sr, i) => {
      const c = sr.warna || WARNA[i % WARNA.length];
      const d = sr.titik.map((p, j) => `${j ? "L" : "M"}${X(p[0]).toFixed(1)} ${Y(p[1]).toFixed(1)}`).join(" ");
      s += `<path d="${d}" fill="none" stroke="${c}" stroke-width="${sr.tebal || 2.2}" ${sr.putus ? 'stroke-dasharray="5 4"' : ""}/>`;
      if (sr.titikTampil !== false) sr.titik.forEach((p) => { s += `<circle cx="${X(p[0]).toFixed(1)}" cy="${Y(p[1]).toFixed(1)}" r="3.2" fill="${c}"/>`; });
    });
    s += "</svg>";
    const leg = b.seri.map((sr, i) => `<span><i style="background:${sr.warna || WARNA[i % WARNA.length]}"></i>${sr.nama}</span>`).join("");
    return `<div class="kartu roc-k">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="roc-wadah">${s}</div><div class="legenda">${leg}</div>${b.cat ? `<div class="j" style="margin-top:8px">${b.cat}</div>` : ""}</div>`;
  }

  const RENDER = {
    teks: (b) => b.html,
    kartu: (b) => `<div class="kartu ${b.kelas || ""}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}${b.html}</div>`,
    sheet: blokSheet,
    dialog: blokDialog,
    tabel: blokTabel,
    uji: blokUji,
    latihan: blokLatihan,
    rumus: blokRumus,
    alur: (b) => `<div class="alur">${b.item.map((x) => `<div><b>${x.b}</b>${x.isi}${x.small ? `<small>${x.small}</small>` : ""}</div>`).join("")}</div>`,
    pohon: (b) => blokPohon(b),
    mrp: (b) => blokMrp(b),
    ahp: (b) => blokAhp(b),
    salin: blokSalin,
    unduh: blokUnduh,
    roc: blokRoc,
  };

  // ---------- blok MRP, pohon, AHP ----------
  // pohon struktur produk
  function blokPohon(b) {
    const item = b.item;
    const hit = {};
    const hitung = (k) => { hit[k] = (hit[k] || 0) + 1; (item[k].anak || []).forEach(([a]) => hitung(a)); };
    b.akar.forEach(hitung);
    const node = (k, q, lv) => {
      const it = item[k];
      const dua = hit[k] > 1 && b.sorot !== false;
      let h = `<li><span class="simpul ${dua ? "dua" : ""}"><b>${esc(k)}</b> ${esc(it.nama)}${q !== null ? ` <i>(${esc(q)})</i>` : ""}<small>L${lv}${it.llc !== undefined && it.llc !== lv ? " · kode level " + it.llc : ""}</small></span>`;
      if (it.anak && it.anak.length) h += `<ul>${it.anak.map(([a, qq]) => node(a, qq, lv + 1)).join("")}</ul>`;
      return h + "</li>";
    };
    let h = `<div class="kartu pohon-k">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="gulir"><div class="pohon">${b.akar.map((k) => `<ul>${node(k, null, 0)}</ul>`).join("")}</div></div>`;
    if (b.cat) h += `<div class="j" style="margin-top:10px">${b.cat}</div>`;
    return h + "</div>";
  }

  // tabel MRP sel demi sel
  const MRP = {};
  function blokMrp(b) {
    MRP[b.id] = b;
    const N = b.minggu;
    const kol = [];
    if (b.pd) kol.push(["0", "Lewat"]);
    if (b.awal) kol.push(["0a", "Awal"]);
    for (let t = 1; t <= N; t++) kol.push([String(t), String(t)]);
    let h = `<div class="mrp kartu" data-id="${b.id}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}`;
    h += `<div class="mrp-atas"><div class="mrp-kendali">
      <button class="tbl alt" data-m="nol" title="Kembali ke awal">${b.isi0 ? "Ke awal" : "Lembar kosong"}</button>
      <button class="tbl alt" data-m="mundur" aria-label="Langkah sebelumnya">◀ Mundur</button>
      <button class="tbl" data-m="maju" aria-label="Langkah berikutnya">Maju ▶</button>
      <button class="tbl alt" data-m="barang">Selesaikan barang ini</button>
      <button class="tbl alt" data-m="semua">Isi semua</button></div>`;
    h += `<div class="mrp-loncat">${b.barang.map((x) => `<button data-loncat="${esc(x.kode)}">${esc(x.kode)} · ${esc(x.nama)}</button>`).join("")}</div>`;
    h += `<div class="mrp-ket" aria-live="polite"></div></div>`;
    h += `<div class="gulir"><table class="mrp-t"><thead><tr><th class="brg"><span class="pjg">Barang</span><span class="pdk">#</span></th><th class="brs"><span class="pjg">Keterangan</span><span class="pdk">Baris</span></th>${kol.map((c) => `<th class="${c[1] === "Lewat" ? "lewat" : ""}">${c[1]}</th>`).join("")}</tr></thead><tbody>`;
    b.barang.forEach((x, xi) => {
      const brs = x.baris ? b.baris.filter(([r]) => x.baris.includes(r)) : b.baris;
      brs.forEach(([r, lab], ri) => {
        h += `<tr class="${ri === 0 ? "awal-brg" : ""} ${xi % 2 ? "ganjil" : ""}">`;
        if (ri === 0) h += `<th class="brg" rowspan="${brs.length}"><b>${esc(x.kode)}<span class="nm"> · ${esc(x.nama)}</span></b><small>${esc(x.info)}</small><small>Level ${x.lv}</small></th>`;
        h += `<th class="brs"><span class="pjg">${lab}</span><span class="pdk" title="${lab}">${r}</span></th>`;
        kol.forEach(([c]) => {
          let t = c === "0a" ? "0" : c;
          let id = `${x.kode}-${r}-${t}`;
          if (c === "0" && r !== "POL") id = "";
          if (c === "0a" && r !== "OH") id = "";
          h += `<td ${id ? `data-c="${esc(id)}"` : 'class="mati"'}></td>`;
        });
        h += "</tr>";
      });
    });
    h += `</tbody></table></div>`;
    h += `<div class="mrp-kode">${b.baris.map(([r, lab]) => `<b>${r}</b> ${lab}`).join(" · ")}</div>`;
    if (b.cat) h += `<div class="j" style="margin-top:12px">${b.cat}</div>`;
    return h + "</div>";
  }
  function pasangMrp(box) {
    const b = MRP[box.dataset.id];
    box._i = 0;
    const L = b.langkah;
    const tampil = () => {
      const i = box._i;
      const isi = {};
      for (let k = 0; k < i; k++) Object.assign(isi, L[k].isi);
      const nol = b.isi0 || {};
      box.querySelectorAll("td[data-c]").forEach((td) => {
        const c = td.dataset.c;
        td.textContent = isi[c] !== undefined ? isi[c] : nol[c] !== undefined ? nol[c] : "";
        td.classList.toggle("bawa", nol[c] !== undefined);
        td.classList.remove("baru", "sumber");
      });
      const ket = box.querySelector(".mrp-ket");
      if (i === 0) {
        ket.innerHTML = b.isi0 ? `<div class="mrp-hit">Awal · ${L.length} langkah</div><div>Sel hijau muda sudah terisi, yaitu hasil catatan MRP yang dibawa ke tabel ini. Tekan <b>Maju</b> untuk mengisi baris biaya satu per satu. Sel baru diberi warna kuning, sel yang dipakai untuk menghitungnya diberi bingkai hijau.</div>`
          : `<div class="mrp-hit">Lembar kosong · ${L.length} langkah</div><div>Kerangka tabel sudah siap seperti di kertas. Tekan <b>Maju</b> untuk mengisi sel satu per satu, urut barang dari level paling atas. Sel baru diberi warna kuning, sel yang dipakai untuk menghitungnya diberi bingkai hijau.</div>`;
      } else {
        const s = L[i - 1];
        Object.keys(s.isi).forEach((c) => { const td = box.querySelector(`td[data-c="${c}"]`); if (td) td.classList.add("baru"); });
        (s.src || []).forEach((c) => { const td = box.querySelector(`td[data-c="${c}"]`); if (td) td.classList.add("sumber"); });
        ket.innerHTML = `<div class="mrp-hit">Langkah ${i} dari ${L.length} · ${esc(s.judul)}</div><div>${s.ket}</div>`;
      }
      box.querySelectorAll("[data-loncat]").forEach((x) => {
        const cur = i > 0 ? L[i - 1].barang : null;
        x.classList.toggle("aktif", x.dataset.loncat === cur);
      });
      box.querySelector('[data-m="mundur"]').disabled = i === 0;
      box.querySelector('[data-m="maju"]').disabled = i === L.length;
      const baru = box.querySelector("td.baru");
      if (baru && box._gulir) {
        const atas = box.querySelector(".mrp-atas").getBoundingClientRect().bottom + 8;
        const rb_ = baru.getBoundingClientRect();
        if (rb_.top < atas) window.scrollBy({ top: rb_.top - atas - 40, behavior: "smooth" });
        else if (rb_.bottom > innerHeight - 10) window.scrollBy({ top: rb_.bottom - innerHeight + 60, behavior: "smooth" });
        const g = baru.closest(".gulir"), r = baru.getBoundingClientRect(), gr = g.getBoundingClientRect();
        if (r.right > gr.right - 10 || r.left < gr.left + 160) g.scrollBy({ left: r.left - gr.left - gr.width / 2, behavior: "smooth" });
      }
    };
    box.addEventListener("click", (e) => {
      const m = e.target.closest("[data-m]");
      const lc = e.target.closest("[data-loncat]");
      box._gulir = true;
      if (lc) {
        const k = lc.dataset.loncat;
        const j = L.findIndex((s) => s.barang === k);
        box._i = j + 1;
      } else if (m) {
        const a = m.dataset.m;
        if (a === "nol") box._i = 0;
        if (a === "mundur") box._i = Math.max(0, box._i - 1);
        if (a === "maju") box._i = Math.min(L.length, box._i + 1);
        if (a === "semua") box._i = L.length;
        if (a === "barang") {
          const cur = box._i > 0 ? L[box._i - 1].barang : L[0].barang;
          let j = box._i;
          while (j < L.length && L[j].barang === cur) j++;
          box._i = Math.max(j, 1);
        }
      } else return;
      tampil();
    });
    box.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight") { box._i = Math.min(L.length, box._i + 1); box._gulir = true; tampil(); }
      if (e.key === "ArrowLeft") { box._i = Math.max(0, box._i - 1); box._gulir = true; tampil(); }
    });
    box.tabIndex = 0;
    tampil();
  }

  // AHP interaktif
  const SKALA = [[1 / 9, "1/9"], [1 / 7, "1/7"], [1 / 5, "1/5"], [1 / 3, "1/3"], [1, "1"], [3, "3"], [5, "5"], [7, "7"], [9, "9"]];
  const pecah = (x) => { const f = SKALA.find(([v]) => Math.abs(v - x) < 1e-6); return f ? f[1] : angka(x, 2); };
  const AHP = {};
  function blokAhp(b) {
    AHP[b.id] = b;
    return `<div class="kartu ahp" data-id="${b.id}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="ahp-isi"></div></div>`;
  }
  function pasangAhp(box) {
    const b = AHP[box.dataset.id];
    const n = b.nama.length;
    const A = b.A.map((r) => r.slice());
    const gambar = () => {
      const col = A[0].map((_, j) => A.reduce((s, r) => s + r[j], 0));
      const Nn = A.map((r) => r.map((x, j) => x / col[j]));
      const w = Nn.map((r) => r.reduce((s, x) => s + x, 0) / n);
      const Aw = A.map((r) => r.reduce((s, x, j) => s + x * w[j], 0));
      const lam = Aw.reduce((s, x, i) => s + x / w[i], 0) / n;
      const RI = { 3: 0.58, 4: 0.9, 5: 1.12, 6: 1.24, 7: 1.32 }[n] || 0;
      const ci = (lam - n) / (n - 1), cr = RI ? ci / RI : 0;
      const nm = b.singkat || b.nama;
      let h = `<div class="lbl">Langkah 1 · Matriks perbandingan berpasangan (ubah sel di atas diagonal)</div><div class="gulir"><table class="t"><thead><tr><th></th>${nm.map((x) => `<th>${esc(x)}</th>`).join("")}</tr></thead><tbody>`;
      A.forEach((r, i) => {
        h += `<tr><th>${esc(b.nama[i])}</th>`;
        r.forEach((x, j) => {
          if (j > i) h += `<td><select data-ij="${i},${j}" aria-label="${esc(b.nama[i])} dibanding ${esc(b.nama[j])}">${SKALA.map(([v, t]) => `<option value="${v}" ${Math.abs(v - x) < 1e-6 ? "selected" : ""}>${t}</option>`).join("")}</select></td>`;
          else h += `<td class="${i === j ? "diag" : "bawah-d"}">${pecah(x)}</td>`;
        });
        h += "</tr>";
      });
      h += `<tr class="sorot"><th>Jumlah kolom</th>${col.map((x) => `<td>${angka(x, 2)}</td>`).join("")}</tr></tbody></table></div>`;
      h += `<div class="lbl" style="margin-top:14px">Langkah 2 dan 3 · Normalisasi (sel ÷ jumlah kolomnya), bobot = rata-rata baris</div><div class="gulir"><table class="t"><thead><tr><th></th>${nm.map((x) => `<th>${esc(x)}</th>`).join("")}<th>Bobot</th><th>Urutan</th></tr></thead><tbody>`;
      const urut = w.map((x, i) => [x, i]).sort((a, c) => c[0] - a[0]).map((x) => x[1]);
      Nn.forEach((r, i) => { h += `<tr class="${urut[0] === i ? "sorot" : ""}"><th>${esc(b.nama[i])}</th>${r.map((x) => `<td>${angka(x, 3)}</td>`).join("")}<td><b>${angka(w[i], 3)}</b></td><td>${urut.indexOf(i) + 1}</td></tr>`; });
      h += `</tbody></table></div>`;
      h += `<div class="kpi"><div><b>${angka(lam, 3)}</b><span>λ maks</span></div><div><b>${angka(ci, 3)}</b><span>CI = (λ − n)/(n − 1)</span></div><div><b>${angka(cr, 3)}</b><span>CR = CI/RI, RI = ${angka(RI, 2)}</span></div><div><b class="${cr <= 0.1 ? "naik" : "turun"}">${cr <= 0.1 ? "Konsisten" : "Belum konsisten"}</b><span>syarat CR ≤ 0,1</span></div></div>`;
      box.querySelector(".ahp-isi").innerHTML = h + (b.cat ? `<div class="j">${b.cat}</div>` : "");
    };
    box.addEventListener("change", (e) => {
      const s = e.target.closest("select[data-ij]");
      if (!s) return;
      const [i, j] = s.dataset.ij.split(",").map(Number);
      A[i][j] = +s.value; A[j][i] = 1 / +s.value;
      gambar();
    });
    gambar();
  }

  // ---------- halaman ----------
  function renderNav(aktif) {
    const total = LANGKAH.filter((l) => l.no).length;
    const sdh = LANGKAH.filter((l) => l.no && selesai.has(l.id)).length;
    let h = `<div class="kemajuan">${sdh} dari ${total} langkah selesai<div class="batang"><i style="width:${(100 * sdh) / total}%"></i></div></div>`;
    K.babak.forEach((b) => {
      h += `<div class="nav-babak"><a href="#${b.langkah[0].id}">${b.judul}</a><ol>`;
      b.langkah.forEach((l) => {
        h += `<li><a href="#${l.id}" class="${l.id === aktif ? "aktif" : ""} ${selesai.has(l.id) ? "selesai" : ""}"><span class="no">${l.no}</span><span>${l.judul}</span></a></li>`;
      });
      h += "</ol></div>";
    });
    $("#samping").innerHTML = h;
  }

  function render() {
    const id = (location.hash || "#peta").slice(1);
    const L = cari(id);
    const i = LANGKAH.indexOf(L);
    const prev = LANGKAH[i - 1], next = LANGKAH[i + 1];
    let h = `<div class="kepala"><h1>${L.judul}</h1>${L.meta ? `<div class="meta">${L.meta}</div>` : ""}</div>`;
    if (L.kenapa) h += `<div class="kenapa j">${L.kenapa}</div>`;
    (L.blok || []).forEach((b) => { h += RENDER[b.t](b); });
    h += `<div class="bawah">${prev ? `<a class="tbl alt" href="#${prev.id}">Sebelumnya</a>` : "<span></span>"}
      <div class="tengah">${L.no ? `<button class="tbl ${selesai.has(L.id) ? "alt" : ""}" data-selesai>${selesai.has(L.id) ? "Sudah ditandai selesai" : "Tandai selesai lalu lanjut"}</button>` : ""}</div>
      ${next ? `<a class="tbl" href="#${next.id}">Lanjut: ${next.no || ""} ${next.judul}</a>` : "<span></span>"}</div>`;
    const isi = $("#isi");
    // koma desimal di dalam LaTeX ditulis {,} supaya tidak dibaca pemisah
    if (sep === ";") h = h.replace(/<code>(=[^<]*)<\/code>/g, (m, f) => "<code>" + f.replace(/,/g, ";") + "</code>");
    h = h.replace(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g, (m) => m.replace(/(\d),(\d)/g, "$1{,}$2"));
    isi.innerHTML = h;
    renderNav(L.id);
    const ck = $("#sk-rumus"); if (ck) ck.checked = modeRumus;
    document.querySelectorAll("[data-sep]").forEach((x) => x.classList.toggle("aktif", x.dataset.sep === sep));
    document.body.classList.remove("menu-buka");
    isi.querySelectorAll(".mrp").forEach(pasangMrp);
    isi.querySelectorAll(".ahp").forEach(pasangAhp);
    requestAnimationFrame(() => setTimeout(() => isi.querySelectorAll(".mark").forEach((m) => m.classList.add("on")), 120));
    const ketik = () => window.MathJax && MathJax.typesetPromise ? MathJax.typesetPromise([isi]).catch(() => {}) : setTimeout(ketik, 200);
    ketik();
    document.title = (L.no ? L.no + " " : "") + L.judul + " · " + K.merek;
  }

  // ---------- event ----------
  document.addEventListener("click", (e) => {
    const td = e.target.closest("td.f, td[data-k]");
    if (td) {
      const buku = td.closest(".buku");
      buku.querySelectorAll("td.pilih").forEach((x) => x.classList.remove("pilih"));
      td.classList.add("pilih");
      $(".nm", buku).textContent = td.dataset.a;
      $(".rm", buku).textContent = td.dataset.f ? fmtRumus(td.dataset.f) : td.dataset.v;
      $(".ket-sel", buku).innerHTML = td.dataset.k || (td.dataset.f ? "Hasilnya " + td.dataset.v : "");
      return;
    }
    const ud = e.target.closest("[data-unduh]");
    if (ud && window.claude && window.claude.use) {
      e.preventDefault();
      const st = ud.parentElement.nextElementSibling;
      st.textContent = "Menyiapkan file…";
      (async () => {
        try {
          const dl = await window.claude.use("downloads");
          if (!dl) { st.textContent = "Unduhan tidak tersedia di tampilan ini. Buka versi GitHub Pages untuk mengunduh."; return; }
          const b64 = (await (await fetch("templat.txt")).text()).trim();
          const bin = atob(b64), arr = new Uint8Array(bin.length);
          for (let i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
          const blob = new Blob([arr]);
          await dl.save({ filename: ud.dataset.unduh, data: blob });
          st.textContent = "File dikirim ke unduhan.";
        } catch (err) { st.textContent = err && err.code === "declined" ? "Unduhan dibatalkan." : "Unduhan gagal di tampilan ini. Buka versi GitHub Pages untuk mengunduh."; }
      })();
      return;
    }
    const sb = e.target.closest("[data-salin]");
    if (sb) {
      const b = SALIN[sb.dataset.salin];
      const t = [b.head.join("\t")].concat(b.rows.map((r) => r.join("\t"))).join("\n");
      salinTeks(t, sb.parentElement.querySelector(".salin-st"));
      return;
    }
    const tr = e.target.closest("#sk-rumus");
    if (tr) { modeRumus = tr.checked; simpan.set(KUNCI + "-rumus", modeRumus); render(); return; }
    const sp = e.target.closest("[data-sep]");
    if (sp) { sep = sp.dataset.sep; simpan.set(KUNCI + "-sep", sep); render(); return; }
    if (e.target.closest("[data-cek]")) {
      const box = e.target.closest(".soal");
      let raw = box.querySelector("input").value.replace(/[%$]|Rp/gi, "").replace(/\s/g, "").replace("−", "-");
      if (/^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(raw)) raw = raw.replace(/\./g, "");
      raw = raw.replace(",", ".");
      const x = parseFloat(raw), k = parseFloat(box.dataset.k), tol = parseFloat(box.dataset.tol);
      const out = box.querySelector(".hasil-cek");
      if (isNaN(x)) { out.textContent = "Isi angkanya dulu."; return; }
      const ok = Math.abs(x - k) <= tol;
      out.innerHTML = (ok ? `<span class="naik">Benar.</span> ` : `<span class="turun">Belum pas.</span> `) + box.dataset.jw;
      return;
    }
    if (e.target.closest("[data-selesai]")) {
      const id = (location.hash || "#peta").slice(1);
      const L = cari(id);
      if (selesai.has(L.id)) selesai.delete(L.id); else selesai.add(L.id);
      simpan.set(KUNCI + "-selesai", [...selesai]);
      const i = LANGKAH.indexOf(L);
      if (selesai.has(L.id) && LANGKAH[i + 1]) location.hash = LANGKAH[i + 1].id; else render();
      return;
    }
    if (e.target.closest("#tbl-menu")) document.body.classList.toggle("menu-buka");
  });
  window.addEventListener("hashchange", () => { render(); window.scrollTo(0, 0); });
  render();
}
