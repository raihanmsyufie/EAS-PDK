lrA={x['v']:x for x in MA['lr']}
SP=MN['spss']
def prow(lab,v,nama):
    x=mpar(lab,v); return [lab if v=='Intercept' else '',nama,a(x['B']),a(x['SE']),a(x['W']),pv(x['p']),'' if v=='Intercept' else a(x['OR'])]
pe_rows=[]
for lab in ['Kereta','Kapal']:
    for v,nm in [('Intercept','Intercept'),('X1','X1_Jarak_km'),('X2=0','[X2=0] Mudah Rusak'),('X2=1','[X2=1] Curah'),('X3=0','[X3=0] Mendesak')]:
        r=prow(lab,v,nm); r[0]=lab if v=='Intercept' else ''; pe_rows.append(r)
B1.append({'id':'mn-5','judul':'Model akhir dan uji serentak','meta':'NOMREG tanpa X4',
 'kenapa':"<p>Setelah X4 keluar, NOMREG dijalankan ulang dengan X1, X2, dan X3. <span class=\"mark\">Uji serentak membandingkan model berprediktor dengan model yang hanya berisi intercept (β0)</span>. Kalau model kosong sama baiknya, prediktor tidak ada gunanya.</p>",
 'blok':[soal_moda([2,3]),
  bawa('model terbaik',['Keputusan','Isi'],[['Prediktor model akhir',mark('X1, X2, X3')],['Klik','Dialog sama dengan langkah 1.4, X4 dikeluarkan dari Factor(s)']],dari=True),
  tab(['Model','AIC','−2 Log Likelihood','Chi-Square','df','Sig.'],[['Intercept Only','971,920',a(SP['m2ll0']),'','',''],['Final','764,622',a(SP['m2ll1']),a(SP['G']),8,'< 0,001']],judul='Model Fitting Information (model akhir)'),
  rumus(r"G=-2\ln\frac{L_0}{L_p}=(-2\ln L_0)-(-2\ln L_p)=%s-%s=%s"%(a(SP['m2ll0']),a(SP['m2ll1']),a(SP['G'])),[[r'L_0','likelihood model β0 saja'],[r'L_p','likelihood model berprediktor'],['df','banyak slope = 2 logit × 4 koefisien = 8']]),
  ujicard('Uji serentak model akhir','Apakah jarak, jenis barang, dan urgensi bersama-sama berpengaruh terhadap pilihan moda?','Menguji signifikansi model secara keseluruhan.',
   'H0: semua β<sub>jk</sub> = 0 (j = Kereta, Kapal; k = slope)<br>H1: minimal ada satu β<sub>jk</sub> ≠ 0','α = 0,05',f"G = {a(SP['G'])}",
   f"χ²(0,05; 8) = {a(MA['chikrit'])}, di Excel <code>=CHISQ.INV.RT(0.05,8)</code>",'Tolak H0 jika G > χ²tabel atau Sig. < α',f"{a(SP['G'])} > {a(MA['chikrit'])} dan Sig. < 0,001, jadi tolak H0",
   'Minimal ada satu prediktor yang berpengaruh terhadap pilihan moda, sehingga model layak dilanjutkan.'),
  catat([f"G = {a(SP['G'])} > χ²(0,05; 8) = {a(MA['chikrit'])} (Sig. < 0,001), tolak H0. Minimal satu prediktor berpengaruh terhadap pilihan moda."]),
  lat([{'q':'Kalau model punya 2 prediktor numerik dan 1 prediktor kategorik 4 kategori, dengan respons 3 kategori, berapa df uji serentak?','k':10,'tol':0.01,'jw':'Numerik 2 × 2 logit = 4, kategorik (4 − 1) × 2 = 6, total 10.'}])]})

B1.append({'id':'mn-6','judul':'Uji parsial model akhir, likelihood ratio dan Wald','meta':'Likelihood Ratio Tests, Parameter Estimates',
 'kenapa':"<p>Ada dua uji parsial di multinomial. <span class=\"mark\">Uji likelihood ratio menilai satu prediktor di semua logit sekaligus, uji Wald menilai satu koefisien di satu logit</span>. Prediktor dipertahankan berdasarkan LR, lalu Wald dipakai untuk membaca di perbandingan mana pengaruhnya signifikan.</p>",
 'blok':[soal_moda([3]),
  tab(['Effect','−2LL of Reduced Model','Chi-Square','df','Sig.'],[[v,a(lrA[v]['m2ll_red']),a(lrA[v]['chi']),lrA[v]['df'],pv(lrA[v]['p'])] for v in ['X1_Jarak_km','X2_Jenis_Barang','X3_Urgensi']],judul='Likelihood Ratio Tests (model akhir)'),
  tab(['Logit','Parameter','B','Std. Error','Wald','Sig.','Exp(B)'],pe_rows,judul='Parameter Estimates (referensi Truk)',sorot=[9]),
  rumus(r"W=\left(\frac{\hat\beta}{SE(\hat\beta)}\right)^2\sim\chi^2_{(1)},\qquad W=\left(\frac{%s}{%s}\right)^2=%s"%(a(mpar('Kereta','X3=0')['B']),a(mpar('Kereta','X3=0')['SE']),a(mpar('Kereta','X3=0')['W'])),judul='Uji Wald satu koefisien (contoh Kereta, Mendesak)'),
  ujicard('Uji Wald [X3=0] Mendesak di logit Kapal vs Truk','Apakah urgensi mendesak mengubah odds memilih Kapal dibanding Truk?','Menguji satu koefisien di satu logit.',
   'H0: β<sub>Kapal, Mendesak</sub> = 0<br>H1: β<sub>Kapal, Mendesak</sub> ≠ 0','α = 0,05',f"W = ({a(mpar('Kapal','X3=0')['B'])}/{a(mpar('Kapal','X3=0')['SE'])})² = {a(mpar('Kapal','X3=0')['W'])}",
   'χ²(0,05; 1) = 3,841','Tolak H0 jika W > 3,841 atau Sig. < α',f"{a(mpar('Kapal','X3=0')['W'])} < 3,841 dan Sig. {a(mpar('Kapal','X3=0')['p'])} > 0,05, jadi gagal tolak H0",
   'Urgensi tidak membedakan pilihan Kapal dan Truk. Pengaruh urgensi signifikan pada perbandingan Kereta dan Truk.'),
  tab(['Prediktor','Keputusan LR','Catatan Wald'],[['X1 jarak','Signifikan, dipertahankan','Signifikan di kedua logit'],['X2 jenis barang','Signifikan, dipertahankan','Keempat dummy signifikan'],['X3 urgensi','Signifikan, dipertahankan','Signifikan di Kereta vs Truk, tidak di Kapal vs Truk']],kiri=[2],judul='Ringkasan uji parsial'),
  catat(['Uji LR, X1 (χ² 87,029), X2 (χ² 113,558), dan X3 (χ² 42,469) signifikan (Sig. < 0,001), jadi model terbaik memuat X1, X2, X3.',
         'Uji Wald, semua koefisien signifikan kecuali [X3=0] di logit Kapal vs Truk (Wald 2,262, Sig. 0,133). X3 tetap dipertahankan karena uji LR-nya signifikan.']),
  jebak(['Satu koefisien Wald tidak signifikan bukan alasan membuang prediktor. Yang dipakai uji LR per prediktor.','Baris dengan B = 0 dan catatan kaki "set to zero because it is redundant" adalah kategori referensi prediktor.'])]})

B1.append({'id':'mn-7','judul':'Uji kesesuaian model dan pseudo R²','meta':'Goodness-of-Fit, Pseudo R-Square',
 'kenapa':"<p>Uji kesesuaian membandingkan frekuensi yang diprediksi model dengan frekuensi teramati. <span class=\"mark\">Di sini H0 justru yang diharapkan, yaitu model sesuai dengan data</span>. Pseudo R² menunjukkan seberapa jauh model lebih baik daripada model kosong.</p>",
 'blok':[soal_moda([4]),
  tab(['Statistik','Chi-Square','df','Sig.'],[['Pearson',a(SP['pearson'][0]),SP['pearson'][1],'< 0,001'],['Deviance',a(SP['deviance'][0]),SP['deviance'][1],a(SP['deviance'][2])]],judul='Goodness-of-Fit'),
  tab(['Ukuran','Nilai'],[['Cox and Snell',a(SP['cs'])],['Nagelkerke',a(SP['nag'])],['McFadden',a(SP['mcf'])]],judul='Pseudo R-Square'),
  rumus(r"R^2_{CS}=1-e^{-G/n},\qquad R^2_{N}=\frac{R^2_{CS}}{1-e^{2\ln L_0/n}},\qquad R^2_{McF}=1-\frac{\ln L_p}{\ln L_0}",judul='Rumus pseudo R²'),
  ujicard('Uji kesesuaian model (Deviance)','Apakah model sesuai dengan data?','Menilai kecocokan model.','H0: model sesuai dengan data<br>H1: model tidak sesuai dengan data','α = 0,05',
   f"Deviance = {a(SP['deviance'][0])}, df = {SP['deviance'][1]}",'χ²(0,05; 856) ≈ 925,1, di Excel <code>=CHISQ.INV.RT(0.05,856)</code>','Tolak H0 jika Sig. < α',
   f"Deviance Sig. {a(SP['deviance'][2])} > 0,05, gagal tolak H0. Pearson Sig. < 0,001, tolak H0.",
   'Hasil dua statistik bertentangan karena 98,8% subpopulasi hanya berisi satu observasi (jarak bernilai kontinu). Kedua uji kurang dapat diandalkan, jadi kebaikan model dibaca dari pseudo R² dan evaluasi klasifikasi.'),
  catat([f"Deviance {a(SP['deviance'][0])} (Sig. 0,999) gagal tolak H0, Pearson {a(SP['pearson'][0])} (Sig. < 0,001) tolak H0. Karena prediktor kontinu membuat hampir semua subpopulasi berisi satu observasi, uji ini kurang valid.",
         f"Nagelkerke R² = {a(SP['nag'])} dan McFadden R² = {a(SP['mcf'])}. McFadden 0,2 sampai 0,4 sudah tergolong baik untuk model logistik."]),
  jebak(['Pada uji kesesuaian, Sig. besar berarti model sesuai. Arah ini kebalikan dari uji serentak.','Catatan kaki Case Processing Summary "The dependent variable has only one value observed in 428 (98.8%) subpopulations" adalah alasan Pearson dan Deviance tidak diandalkan.'])]})

# ---- 1.8 model & OR
def g(lab):
    t={x['v']:x['B'] for x in MA['tab'][lab]}
    s=f"{a(t['Intercept'])} {'+' if t['X1']>=0 else '−'} {a(abs(t['X1']),4)}X_1 {'+' if t['X2=0']>=0 else '−'} {a(abs(t['X2=0']))}X_{{2(0)}} {'+' if t['X2=1']>=0 else '−'} {a(abs(t['X2=1']))}X_{{2(1)}} {'+' if t['X3=0']>=0 else '−'} {a(abs(t['X3=0']))}X_{{3(0)}}"
    return s
B1.append({'id':'mn-8','judul':'Model logit dan interpretasi odds ratio','meta':'Exp(B) dibaca terhadap dua referensi',
 'kenapa':"<p>Koefisien multinomial selalu dibaca berpasangan, yaitu kategori respons yang dibandingkan dan kategori referensinya. <span class=\"mark\">Exp(B) adalah berapa kali odds memilih kategori itu dibanding Truk berubah</span>, dengan prediktor lain dianggap tetap.</p>",
 'blok':[soal_moda([5]),
  rumus(r"\begin{aligned}\hat g_{\text{Kereta}}(\mathbf{x})&=%s\\ \hat g_{\text{Kapal}}(\mathbf{x})&=%s\end{aligned}"%(g('Kereta'),g('Kapal')),
   [[r'X_{2(0)}','1 kalau barang mudah rusak'],[r'X_{2(1)}','1 kalau barang curah'],[r'X_{3(0)}','1 kalau urgensi mendesak'],[r'\hat g_{\text{Kereta}}','ln[P(Kereta)/P(Truk)]']],'Model logit (B lengkap dipakai saat menghitung)'),
  tab(['Logit','Prediktor','Exp(B)','Interpretasi'],[
   ['Kereta vs Truk','Jarak',a(mpar('Kereta','X1')['OR']),'Tiap tambahan 1 km, odds memilih Kereta dibanding Truk naik 1,004 kali. Untuk 100 km, e<sup>100×0,004331</sup> = 1,54 kali'],
   ['Kereta vs Truk','Mudah Rusak',a(mpar('Kereta','X2=0')['OR']),'Odds barang mudah rusak memilih Kereta dibanding Truk 2,696 kali odds barang umum'],
   ['Kereta vs Truk','Curah',a(mpar('Kereta','X2=1')['OR']),'Odds barang curah memilih Kereta dibanding Truk 6,417 kali odds barang umum'],
   ['Kereta vs Truk','Mendesak',a(mpar('Kereta','X3=0')['OR']),'Odds pengiriman mendesak memilih Kereta dibanding Truk 0,174 kali odds pengiriman reguler, atau 1/0,174 = 5,75 kali lebih kecil'],
   ['Kapal vs Truk','Jarak',a(mpar('Kapal','X1')['OR']),'Tiap tambahan 1 km, odds memilih Kapal dibanding Truk naik 1,005 kali'],
   ['Kapal vs Truk','Mudah Rusak',a(mpar('Kapal','X2=0')['OR']),'Odds barang mudah rusak memilih Kapal dibanding Truk 0,284 kali odds barang umum'],
   ['Kapal vs Truk','Curah',a(mpar('Kapal','X2=1')['OR']),'Odds barang curah memilih Kapal dibanding Truk 10,174 kali odds barang umum']],kiri=[3],judul='Interpretasi odds ratio'),
  rumus(r"OR_{c\text{ satuan}}=e^{c\hat\beta},\qquad e^{100\times 0{,}004331}=1{,}542",judul='OR untuk kenaikan lebih dari satu satuan'),
  catat(['Jarak yang makin jauh menaikkan odds memilih Kereta dan Kapal dibanding Truk.','Barang curah paling kuat mendorong pilihan Kapal (OR 10,174) dan Kereta (OR 6,417) dibanding Truk, relatif terhadap barang umum.','Pengiriman mendesak menurunkan odds memilih Kereta dibanding Truk (OR 0,174), jadi pengiriman mendesak cenderung memakai Truk.']),
  jebak(['OR membandingkan <b>odds</b>, bukan peluang. OR 2 bukan berarti peluang naik dua kali.','B jarak tampil .004 di layar. Klik dua kali tabel lalu sel B untuk melihat 0,004331. Pakai angka lengkap saat menghitung peluang.','Interpretasi dummy selalu menyebut kategori referensi prediktor (barang umum, urgensi reguler) dan kategori referensi respons (Truk).']),
  lat([{'q':'Berapa OR memilih Kapal dibanding Truk untuk tambahan jarak 200 km? (B jarak logit Kapal = 0,005206)','k':round(math.exp(200*0.005206),3),'tol':0.005,'jw':f"e<sup>200 × 0,005206</sup> = e<sup>1,0412</sup> = {a(math.exp(200*0.005206))}."}])]})
