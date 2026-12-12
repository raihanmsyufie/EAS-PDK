# ================= BABAK 1 MULTINOMIAL =================
B1=[]
yc=MN['Ycount']; n=MN['n']
ct=MN['ct']
def ctrows(v,labs):
    t=ct[v]['tab']; out=[]
    for i,l in enumerate(labs):
        s=sum(t[i]); out.append([l]+[f"{t[i][j]} ({pc(t[i][j]/s)})" for j in range(3)]+[str(s)])
    return out
B1.append({'id':'mn-1','judul':'Kasus moda dan kapan multinomial dipakai','meta':'CPMK5 · regresi logistik multinomial',
 'kenapa':"<p>Moda Kereta, Kapal, dan Truk tidak punya urutan. Truk tidak lebih tinggi dari Kapal, jadi model biner tidak cukup dan model ordinal tidak cocok. "
 "<span class=\"mark\">Regresi logistik multinomial memilih satu kategori sebagai pembanding, lalu membentuk satu persamaan logit untuk tiap kategori lain</span>. Dengan tiga kategori, terbentuk dua logit, yaitu Kereta dibanding Truk dan Kapal dibanding Truk.</p>",
 'blok':[soal_moda(),
  tab(['Ciri respons','Model','Banyak persamaan'],[['2 kategori','Logistik biner','1 logit'],['≥ 3 kategori tanpa urutan','Logistik multinomial','K − 1 logit, tiap logit punya koefisien sendiri'],['≥ 3 kategori berurutan','Logistik ordinal','K − 1 logit kumulatif, satu set koefisien']],judul='Memilih model'),
  rumus(r"\ln\left[\frac{P(Y=j\mid\mathbf{x})}{P(Y=K\mid\mathbf{x})}\right]=g_j(\mathbf{x})=\beta_{j0}+\beta_{j1}X_1+\cdots+\beta_{jp}X_p,\quad j=1,\dots,K-1",
        [['K','kategori referensi (Truk)'],['g_j','logit kategori j dibanding referensi'],[r'\beta_{jp}','koefisien prediktor p di logit j']],'Bentuk model'),
  rumus(r"\pi_j(\mathbf{x})=\frac{e^{g_j(\mathbf{x})}}{1+\sum_{m=1}^{K-1}e^{g_m(\mathbf{x})}},\qquad \pi_K(\mathbf{x})=\frac{1}{1+\sum_{m=1}^{K-1}e^{g_m(\mathbf{x})}}",judul='Peluang tiap kategori'),
  tab(['Prediktor','Skala','Banyak koefisien di model'],[['X1 jarak (km)','Rasio','2 (satu per logit)'],['X2 jenis barang, 3 kategori','Nominal','(3 − 1) × 2 = 4'],['X3 urgensi, 2 kategori','Nominal','(2 − 1) × 2 = 2'],['X4 ukuran perusahaan, 3 kategori','Nominal','(3 − 1) × 2 = 4'],['Total slope','','12, jadi df uji serentak model awal = 12']],judul='Hitung banyak parameter sebelum membuka SPSS'),
  jebak(['Banyak koefisien satu prediktor kategorik = (K − 1)(c − 1), dengan K kategori respons dan c kategori prediktor.','Kategori referensi mengubah cara membaca koefisien, tetapi tidak mengubah peluang prediksi akhir.'])]})

B1.append({'id':'mn-2','judul':'Statistik deskriptif dan cek imbalanced','meta':'Frequencies, Means, Crosstabs',
 'kenapa':"<p>Sebelum memodelkan, lihat dulu distribusi moda dan bagaimana tiap prediktor berbeda antarmoda. <span class=\"mark\">Proporsi kategori respons menentukan apakah akurasi nanti bisa dipercaya</span>. Kalau satu kategori mendominasi, model bisa terlihat akurat hanya karena menebak kategori itu.</p>",
 'blok':[soal_moda([0]),
  dialog('Crosstabs','Analyze > Descriptive Statistics > Crosstabs',[
   {'l':'Row(s)','daftar':['X2_Jenis_Barang','X3_Urgensi','X4_Ukuran_Perusahaan'],'a':'Semua prediktor kategorik dimasukkan sekaligus, satu OK menghasilkan semua tabel silang.'},
   {'l':'Column(s)','daftar':['Y_Moda'],'a':'Respons di kolom supaya persentase baris terbaca sebagai distribusi moda dalam tiap kategori prediktor.'},
   {'seksi':'Cells...'},{'cek':True,'l':'Observed'},{'cek':True,'l':'Expected','a':'Expected dipakai untuk cek syarat chi-square di langkah berikutnya.'},{'cek':True,'l':'Row','a':'Persentase baris, yaitu porsi tiap moda dalam satu kategori prediktor.'},
   {'seksi':'Statistics...'},{'cek':True,'l':'Chi-square','a':'Sekalian dicentang supaya uji independensi langkah 1.3 tidak perlu klik ulang.'}]),
  kartu('Klik pendukung',ul(['<code>Analyze > Descriptive Statistics > Frequencies</code>, Variable(s) = Y_Moda. Ambil Frequency dan Percent.','<code>Analyze > Compare Means > Means</code>, Dependent List = X1_Jarak_km, Independent List = Y_Moda. Ambil Mean dan Std. Deviation.'])),
  tab(['Moda','Frequency','Percent'],[[mY[i],yc[i],pc(yc[i]/n)] for i in range(3)]+[['Total',n,'100%']],judul='Frequencies Y_Moda'),
  tab(['Moda','Rata-rata jarak (km)','Standar deviasi'],[[mY[i],a(MN['X1mean'][i][0],2),a(MN['X1mean'][i][1],2)] for i in range(3)]+[['Total',a(MN['X1mean'][3][0],2),a(MN['X1mean'][3][1],2)]],judul='Means X1 menurut moda'),
  tab(['X2 jenis barang','Kereta','Kapal','Truk','Total'],ctrows('X2_Jenis_Barang',['Mudah Rusak','Curah','Umum']),judul='Crosstabs X2 × moda (count dan % baris)'),
  tab(['X3 urgensi','Kereta','Kapal','Truk','Total'],ctrows('X3_Urgensi',['Mendesak','Reguler']),judul='Crosstabs X3 × moda'),
  tab(['X4 ukuran perusahaan','Kereta','Kapal','Truk','Total'],ctrows('X4_Ukuran_Perusahaan',['Menengah','Besar','Kecil']),judul='Crosstabs X4 × moda'),
  rumus(r"\text{Rasio imbalance}=\frac{n_{\text{terbesar}}}{n_{\text{terkecil}}}=\frac{%d}{%d}=%s"%(max(yc),min(yc),a(max(yc)/min(yc),2)),judul='Cek imbalanced'),
  tab(['Yang dicari','Angka','Artinya'],[['Kategori terbanyak','Kapal 39,3%','Akurasi model harus jauh di atas 39,3% supaya berarti'],['Rasio imbalance',a(max(yc)/min(yc),2)+' : 1','Masih relatif seimbang, tidak perlu balancing'],
    ['Jarak','Kapal dan Kereta lebih jauh dari Truk','Calon prediktor kuat'],['X4 ukuran perusahaan','Persentase baris hampir sama','Calon prediktor lemah']],kiri=[2]),
  catat([f"Moda terbanyak Kapal ({yc[1]} pengiriman, 39,3%), lalu Kereta ({yc[0]}, 35,1%) dan Truk ({yc[2]}, 25,6%). Rasio kategori terbesar dan terkecil {a(max(yc)/min(yc),2)} : 1 sehingga respons relatif seimbang.",
         f"Rata-rata jarak pengiriman Kapal {a(MN['X1mean'][1][0],1)} km dan Kereta {a(MN['X1mean'][0][0],1)} km, lebih jauh daripada Truk {a(MN['X1mean'][2][0],1)} km.",
         "Barang curah paling banyak dikirim dengan Kapal, sedangkan pengiriman mendesak lebih banyak memakai Truk."]),
  lat([{'q':'Berapa % pengiriman barang Curah yang memakai Kapal? (tulis angkanya saja)','k':round(100*ct['X2_Jenis_Barang']['tab'][1][1]/sum(ct['X2_Jenis_Barang']['tab'][1]),1),'tol':0.15,'unit':'%','jw':f"{ct['X2_Jenis_Barang']['tab'][1][1]} dari {sum(ct['X2_Jenis_Barang']['tab'][1])} pengiriman curah, jadi {pc(ct['X2_Jenis_Barang']['tab'][1][1]/sum(ct['X2_Jenis_Barang']['tab'][1]))}."}])]})

def chi_rows():
    out=[]
    for v,lab in [('X2_Jenis_Barang','X2 Jenis barang'),('X3_Urgensi','X3 Urgensi'),('X4_Ukuran_Perusahaan','X4 Ukuran perusahaan')]:
        c=ct[v]; out.append([lab,a(c['chi']),c['df'],pv(c['p']),a(c['V']),a(c['minex'],2),'Tolak H0' if c['p']<0.05 else 'Gagal tolak H0'])
    return out
from scipy import stats as _st
c2=ct['X2_Jenis_Barang']
B1.append({'id':'mn-3','judul':'Uji independensi moda dengan prediktor kategorik','meta':'Crosstabs, Chi-square',
 'kenapa':"<p>Uji independensi menjawab pertanyaan sederhana, yaitu apakah distribusi moda berbeda antarkategori prediktor. <span class=\"mark\">Prediktor yang tidak berhubungan dengan moda sejak awal biasanya juga tidak signifikan di model</span>, jadi hasil ini jadi petunjuk sebelum NOMREG dijalankan.</p>",
 'blok':[soal_moda([1]),
  rumus(r"\chi^2=\sum_{i}\sum_{j}\frac{(O_{ij}-E_{ij})^2}{E_{ij}},\qquad E_{ij}=\frac{n_{i\cdot}\,n_{\cdot j}}{n},\qquad df=(b-1)(k-1)",[[r'O_{ij}','frekuensi teramati'],[r'E_{ij}','frekuensi harapan'],['b, k','banyak baris dan kolom']]),
  ujicard('Uji independensi X2 jenis barang dengan moda','Apakah pilihan moda bergantung pada jenis barang?','Mengetahui hubungan jenis barang dan moda pengiriman.',
   'H0: jenis barang dan moda saling bebas<br>H1: jenis barang dan moda tidak saling bebas','α = 0,05',
   f"χ² = {a(c2['chi'])} (Pearson Chi-Square di tabel Chi-Square Tests), df = (3 − 1)(3 − 1) = 4",
   f"χ²(0,05; 4) = {a(_st.chi2.ppf(.95,4))}, di Excel <code>=CHISQ.INV.RT(0.05,4)</code>",'Tolak H0 jika χ² > χ²tabel atau Sig. < α',
   f"{a(c2['chi'])} > {a(_st.chi2.ppf(.95,4))} dan Sig. {pv(c2['p'])} < 0,05, jadi tolak H0",
   'Pilihan moda bergantung pada jenis barang.'),
  tab(['Prediktor','χ²','df','Sig.',"Cramer's V",'E minimum','Keputusan'],chi_rows(),judul='Ringkasan semua prediktor kategorik',sorot=[2]),
  kartu('Prediktor numerik X1',"<p class='j'>Jarak tidak diuji dengan chi-square karena nilainya kontinu. Hubungannya dengan moda dibaca dari rata-rata per moda di langkah 1.2, lalu diuji langsung di model lewat uji likelihood ratio. Kalau soal tetap meminta chi-square, jarak dikelompokkan dulu lewat <code>Transform > Visual Binning</code>.</p>"),
  rumus(r"V=\sqrt{\frac{\chi^2}{n\,(\min(b,k)-1)}}=\sqrt{\frac{%s}{%d\times 2}}=%s"%(a(c2['chi']),n,a(c2['V'])),judul="Kekuatan hubungan, Cramer's V"),
  catat(["X2 jenis barang (χ² 85,946, Sig. < 0,001) dan X3 urgensi (χ² 33,930, Sig. < 0,001) berhubungan dengan moda.",
         "X4 ukuran perusahaan tidak berhubungan dengan moda (χ² 1,543, Sig. 0,819), jadi diduga tidak signifikan di model.",
         "Semua frekuensi harapan di atas 5 sehingga syarat uji chi-square terpenuhi."]),
  jebak(['Pakai baris <b>Pearson Chi-Square</b>, bukan Likelihood Ratio atau Linear-by-Linear Association.','Syarat chi-square, frekuensi harapan kurang dari 5 maksimal 20% sel. Lihat catatan kaki di bawah tabel Chi-Square Tests.'])]})

# ---- 1.4 model awal
lrW={x['v']:x for x in MW['lr']}
x4=MN['lrX4']
B1.append({'id':'mn-4','judul':'Model awal NOMREG dengan empat prediktor','meta':'Multinomial Logistic Regression',
 'kenapa':"<p>Model awal memasukkan semua prediktor supaya terlihat mana yang benar-benar berpengaruh setelah prediktor lain dikendalikan. <span class=\"mark\">Satu prediktor multinomial punya beberapa koefisien, jadi keputusan membuang prediktor diambil dari uji likelihood ratio, bukan dari Wald satu baris</span>.</p>",
 'blok':[soal_moda([2,3]),
  dialog('Multinomial Logistic Regression','Analyze > Regression > Multinomial Logistic',[
   {'l':'Dependent','v':'Y_Moda(Last)','a':'Tombol Reference Category, pilih Last Category. Truk berkode 2, kode terbesar, jadi jadi referensi. Kalau soal minta referensi lain, pilih Custom dan isi kodenya.'},
   {'l':'Factor(s)','daftar':['X2_Jenis_Barang','X3_Urgensi','X4_Ukuran_Perusahaan'],'a':'Prediktor kategorik masuk Factor. SPSS otomatis membuat dummy dengan kategori terakhir sebagai referensi.'},
   {'l':'Covariate(s)','daftar':['X1_Jarak_km'],'a':'Prediktor numerik masuk Covariate.'}],['OK','Paste','Reset','Cancel','Help']),
  dialog('Multinomial Logistic Regression: Statistics','tombol Statistics...',[
   {'cek':True,'l':'Case processing summary'},{'seksi':'Model'},{'cek':True,'l':'Pseudo R-square','a':'Cox and Snell, Nagelkerke, McFadden.'},{'cek':False,'l':'Step summary'},
   {'cek':True,'l':'Model fitting information','a':'Isinya −2 Log Likelihood model kosong dan model akhir, plus uji serentak.'},{'cek':True,'l':'Information criteria'},{'cek':True,'l':'Cell probabilities','a':'Boleh tidak dicentang, tabelnya panjang.'},
   {'cek':True,'l':'Classification table','a':'Confusion matrix 3×3, dipakai di babak 3.'},{'cek':True,'l':'Goodness-of-fit','a':'Pearson dan Deviance.'},
   {'seksi':'Parameters'},{'cek':True,'l':'Estimates','a':'Tabel B, SE, Wald, Sig., Exp(B).'},{'cek':True,'l':'Likelihood ratio tests','a':'Uji parsial per prediktor, dasar memilih model terbaik.'},{'l':'Confidence interval (%)','v':'95'}]),
  tab(['Model','−2 Log Likelihood','Chi-Square','df','Sig.'],[['Intercept Only',a(MW['m2ll0']),'','',''],['Final',a(MW['m2ll1']),a(MW['G']),MW['dfG'],pv(MW['pG'])]],judul='Model Fitting Information (model awal)'),
  tab(['Effect','−2LL of Reduced Model','Chi-Square','df','Sig.'],[[l,a(lrW[v]['m2ll_red']),a(lrW[v]['chi']),lrW[v]['df'],pv(lrW[v]['p'])] for v,l in [('X1_Jarak_km','X1_Jarak_km'),('X2_Jenis_Barang','X2_Jenis_Barang'),('X3_Urgensi','X3_Urgensi'),('X4_Ukuran_Perusahaan','X4_Ukuran_Perusahaan')]],judul='Likelihood Ratio Tests (model awal)',sorot=[3]),
  rumus(r"G_{\text{parsial}}=(-2\ln L_{\text{tanpa }X})-(-2\ln L_{\text{penuh}})\sim\chi^2_{(df)},\qquad df=(K-1)(c-1)",[['K','kategori respons'],['c','kategori prediktor, numerik dihitung c = 2']],'Uji likelihood ratio per prediktor'),
  ujicard('Uji parsial (likelihood ratio) X4 ukuran perusahaan','Apakah ukuran perusahaan masih berpengaruh setelah jarak, jenis barang, dan urgensi masuk model?','Menentukan apakah X4 layak dipertahankan.',
   'H0: β<sub>Kereta,X4(0)</sub> = β<sub>Kereta,X4(1)</sub> = β<sub>Kapal,X4(0)</sub> = β<sub>Kapal,X4(1)</sub> = 0<br>H1: minimal ada satu yang ≠ 0','α = 0,05',
   f"G = {a(lrW['X4_Ukuran_Perusahaan']['m2ll_red'])} − {a(MW['m2ll1'])} = {a(x4['chi'])}, df = (3 − 1)(3 − 1) = 4",
   f"χ²(0,05; 4) = 9,488, di Excel <code>=CHISQ.INV.RT(0.05,4)</code>",'Tolak H0 jika G > χ²tabel atau Sig. < α',
   f"{a(x4['chi'])} < 9,488 dan Sig. {a(x4['p'])} > 0,05, jadi gagal tolak H0",
   'Ukuran perusahaan tidak berpengaruh terhadap pilihan moda, sehingga X4 dikeluarkan dan model dijalankan ulang dengan X1, X2, X3.'),
  catat([f"Uji serentak model awal G = {a(MW['G'])}, df 12, Sig. < 0,001, model awal signifikan.",
         f"Uji LR X4 G = {a(x4['chi'])}, df 4, Sig. {a(x4['p'])} > 0,05 sehingga X4 tidak signifikan dan dikeluarkan. X1, X2, X3 signifikan (Sig. < 0,001)."]),
  jebak(['Nilai −2 Log Likelihood di NOMREG dihitung per subpopulasi (kombinasi nilai prediktor). Model awal dan model akhir punya subpopulasi berbeda, jadi −2LL dua run <b>tidak boleh dikurangkan langsung</b>. Keputusan membuang X4 diambil dari tabel Likelihood Ratio Tests.',
         'Baris Intercept di tabel Likelihood Ratio Tests bernilai 0 dan tidak diinterpretasi.']),
  bawa('model terbaik',['Keputusan','Isi'],[['Prediktor model akhir',mark('X1 jarak, X2 jenis barang, X3 urgensi')],['Dikeluarkan','X4 ukuran perusahaan (LR Sig. 0,609)'],['Langkah berikutnya','Jalankan ulang NOMREG tanpa X4']])]})
