# -*- coding: utf-8 -*-
import json, math
H=json.load(open('/home/claude/eas/_build/hasil.json'))
MN=H['mn']; OR=H['or']
def a(x,d=3):
    if isinstance(x,str): return x
    s=f"{abs(x):,.{d}f}".replace(',', 'X').replace('.', ',').replace('X','.')
    return ('−' if x<0 and round(abs(x),d)!=0 else '')+s
def pv(p): return '< 0,001' if p<0.001 else a(p)
def pc(x,d=1): return a(x*100,d)+'%'
def xl(x,d=3): return f"{x:.{d}f}"
def mark(t): return f'<span class="mark">{t}</span>'
def tab(head,rows,kiri=(),sorot=(),judul=None,kelas=''):
    d={'t':'tabel','head':head,'rows':[[str(c) for c in r] for r in rows],'kiri':list(kiri),'sorot':list(sorot),'kelas':kelas}
    if judul: d['judul']=judul
    return d
def tabhtml(head,rows,kiri=()):
    h='<div class="gulir"><table class="t"><thead><tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr></thead><tbody>'
    for r in rows: h+='<tr>'+''.join(f'<td class="{"kiri" if j in kiri else ""}">{c}</td>' for j,c in enumerate(r))+'</tr>'
    return h+'</tbody></table></div>'
def kartu(judul,html,kelas=''): return {'t':'kartu','judul':judul,'html':html,'kelas':kelas}
def teks(html): return {'t':'teks','html':f'<div class="cerita j">{html}</div>'}
def ul(items): return '<ul>'+''.join(f'<li>{i}</li>' for i in items)+'</ul>'
def ol(items): return '<ol class="kertas">'+''.join(f'<li><div>{i}</div></li>' for i in items)+'</ol>'
def catat(items,judul='Yang dicatat di lembar jawaban'): return kartu(judul,ul(items),'catat')
def jebak(items): return kartu('Jebakan',ul(items),'jebak')
def rangkum(items): return kartu('Rangkuman',ul(items),'rangkum')
def bawa(judul,head,rows,dari=False): return kartu(('Bawaan dari langkah sebelumnya · ' if dari else 'Dibawa ke langkah berikutnya · ')+judul,tabhtml(head,rows),'bawa-k')
def rumus(tex,ket=None,judul=None):
    d={'t':'rumus','tex':tex}
    if ket: d['ket']=ket
    if judul: d['judul']=judul
    return d
def uji(judul,baris): return {'t':'uji','judul':judul,'baris':baris}
def dialog(judul,path,baris,tombol=None):
    d={'t':'dialog','judul':judul,'path':path,'baris':baris}
    if tombol: d['tombol']=tombol
    return d
def lat(soal,judul='Coba dulu'): return {'t':'latihan','judul':judul,'soal':soal}
def alur(item): return {'t':'alur','item':item}
def sheet(kol,baris,judul=None,tabs=None,aktif=None,cat=None):
    d={'t':'sheet','kol':kol,'baris':baris}
    if judul: d['judul']=judul
    if tabs: d['tabs']=tabs; d['aktif']=aktif
    if cat: d['cat']=cat
    return d
def flag(w): return '<span class="flag w">Wajib</span>' if w else '<span class="flag e">Esensial</span>'
def ujicard(judul,perm,tuj,hip,alpha,stat,tabel,daerah,kep,kes):
    return uji(judul,[['Permasalahan',perm],['Tujuan',tuj],['Hipotesis',hip],['Tingkat signifikansi',alpha],['Statistik uji',stat],['Statistik tabel',tabel],['Daerah penolakan',daerah],['Keputusan',kep],['Kesimpulan',kes]])

# ---------- angka sering dipakai ----------
mY=['Kereta','Kapal','Truk']; oY=['Lambat','Normal','Cepat']
MA=MN['res']['akhir']; MW=MN['res']['awal']
def mpar(lab,v,src=MA):
    return [x for x in src['tab'][lab] if x['v']==v][0]
OP={x['v']:x for x in OR['par']}
th1=OR['par'][0]; th2=OR['par'][1]; bX1=OR['par'][2]; bX2=OR['par'][3]; bX3=OR['par'][4]
EVo=OR['ev']; EVm=MN['ev']

# ---------- kartu soal ----------
DIT_M=['Buat statistik deskriptif tiap variabel menurut moda dan periksa apakah data respons timpang (<i>imbalanced</i>).',
 'Uji independensi antara moda dan tiap prediktor kategorik.',
 'Estimasi parameter model regresi logistik multinomial dengan semua prediktor, lalu lakukan uji serentak.',
 'Lakukan uji parsial dan tentukan model terbaik.',
 'Uji kesesuaian model dan laporkan pseudo R².',
 'Tuliskan model logit dari model terbaik dan interpretasikan <i>odds ratio</i>.',
 'Hitung peluang tiap moda dan prediksi moda untuk pengiriman berjarak <b>500 km</b>, barang <b>curah</b>, urgensi <b>mendesak</b>.',
 'Evaluasi model dengan <i>confusion matrix</i>, metrik per kategori, rata-rata macro dan weighted, serta ROC dan AUC per kategori.']
def soal_moda(akt=()):
    p=("<p class='j'>Sebuah perusahaan logistik mencatat <b>450 pengiriman</b> barang. Moda yang dipilih (Y) adalah <b>Kereta (0), Kapal (1), atau Truk (2)</b>. "
       "Prediktor yang dicatat adalah <b>X1 jarak pengiriman (km)</b>, <b>X2 jenis barang</b> (0 mudah rusak, 1 curah, 2 umum), <b>X3 urgensi</b> (0 mendesak, 1 reguler), "
       "dan <b>X4 ukuran perusahaan pengirim</b> (0 menengah, 1 besar, 2 kecil). Gunakan <b>Truk sebagai kategori referensi</b> respons dan kategori terakhir sebagai referensi tiap prediktor kategorik, dengan α = 0,05.</p>")
    dit='<div class="dit"><b class="lbl-d">Ditanya</b><ol type="a">'+''.join(f'<li>{mark(t) if i in akt else t}</li>' for i,t in enumerate(DIT_M))+'</ol></div>'
    return kartu('Soal · Pilihan moda pengiriman',p+dit,'soal')
DIT_O=['Buat statistik deskriptif tiap variabel menurut ketepatan waktu dan periksa apakah data respons timpang.',
 'Uji independensi antara ketepatan waktu dan jenis layanan.',
 'Estimasi parameter regresi logistik ordinal, lalu lakukan uji serentak dan uji parsial.',
 'Uji kesesuaian model dan uji asumsi garis sejajar (<i>parallel lines</i>).',
 'Tuliskan model logit kumulatif dan interpretasikan <i>odds ratio</i>.',
 'Hitung peluang tiap kategori dan prediksinya untuk pengiriman dengan <b>X1 = 60</b>, <b>X2 = 5</b>, layanan <b>Express</b>.',
 'Buat <i>confusion matrix</i>, lalu hitung metrik per kategori serta rata-rata macro, weighted, dan micro.',
 'Dengan pendekatan <i>one-vs-rest</i> dan threshold <b>0,1 sampai 0,9</b>, hitung TP, FP, FN, TN, TPR, dan FPR tiap kategori, gambar kurva ROC, lalu hitung AUC.']
def soal_kirim(akt=()):
    p=("<p class='j'>Data <b>200 pengiriman</b> dipakai untuk memodelkan ketepatan waktu pengiriman (Y) dengan kategori berurutan <b>1 Lambat, 2 Normal, 3 Cepat</b>. "
       "Prediktornya <b>X1</b> dan <b>X2</b> (numerik) serta <b>X3 jenis layanan</b> (0 Reguler, 1 Express). Gunakan α = 0,05.</p>")
    dit='<div class="dit"><b class="lbl-d">Ditanya</b><ol type="a">'+''.join(f'<li>{mark(t) if i in akt else t}</li>' for i,t in enumerate(DIT_O))+'</ol></div>'
    return kartu('Soal · Ketepatan waktu pengiriman',p+dit,'soal')
