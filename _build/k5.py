# ================= BABAK 2 ORDINAL =================
B2=[]
oc=OR['Ycount']; no=OR['n']; mm=OR['means']; xt=OR['X3tab']; xc=OR['X3chi']
B2.append({'id':'or-1','judul':'Kasus ketepatan waktu dan kapan ordinal dipakai','meta':'CPMK6 · regresi logistik ordinal',
 'kenapa':"<p>Lambat, Normal, dan Cepat punya urutan yang jelas. Kalau dipaksa memakai multinomial, urutan itu terbuang dan koefisiennya jadi dua kali lebih banyak. "
 "<span class=\"mark\">Regresi logistik ordinal memodelkan peluang kumulatif P(Y ≤ j) dengan satu set koefisien untuk semua batas kategori</span>. Yang berbeda antarbatas hanya titik potongnya (θ).</p>",
 'blok':[soal_kirim(),
  rumus(r"\text{logit}\,P(Y\le j\mid\mathbf{x})=\ln\frac{P(Y\le j)}{P(Y>j)}=\theta_j-(\beta_1X_1+\cdots+\beta_pX_p),\quad j=1,\dots,J-1",
   [[r'\theta_j','titik potong (threshold), θ1 < θ2'],[r'\beta_k','koefisien, sama untuk semua j (proportional odds)'],['J','banyak kategori = 3']],'Model logit kumulatif versi SPSS'),
  rumus(r"P(Y=1)=P(Y\le1),\qquad P(Y=2)=P(Y\le2)-P(Y\le1),\qquad P(Y=3)=1-P(Y\le2)",judul='Peluang tiap kategori dari peluang kumulatif'),
  tab(['Aspek','Multinomial','Ordinal'],[['Urutan kategori','Diabaikan','Dipakai'],['Persamaan','K − 1 logit biasa','K − 1 logit kumulatif'],['Koefisien per prediktor','K − 1 set','1 set'],['df uji serentak','(K − 1) × banyak slope','banyak slope'],['Uji khas','–','Garis sejajar (parallel lines)'],['Menu SPSS','Multinomial Logistic','Ordinal (PLUM)']],judul='Beda multinomial dan ordinal'),
  jebak(['Tanda minus di depan β. B positif berarti P(Y ≤ j) turun, jadi observasi cenderung ke kategori <b>lebih tinggi</b> (Cepat).','Urutan kode Y menentukan arah. Di data ini kode makin besar makin cepat.'])]})

B2.append({'id':'or-2','judul':'Statistik deskriptif dan cek imbalanced','meta':'Frequencies, Means, Crosstabs',
 'kenapa':"<p>Langkah ini sama seperti multinomial. <span class=\"mark\">Yang dilihat adalah distribusi tiga kategori ketepatan waktu dan pola tiap prediktor dari Lambat ke Cepat</span>. Pola yang naik atau turun teratur memberi petunjuk tanda koefisien di model.</p>",
 'blok':[soal_kirim([0]),
  tab(['Y','Frequency','Percent'],[[oY[i],oc[i],pc(oc[i]/no)] for i in range(3)]+[['Total',no,'100%']],judul='Frequencies Y'),
  tab(['Y','Rata-rata X1','SD X1','Rata-rata X2','SD X2'],[[oY[i],a(mm['X1'][i][0],2),a(mm['X1'][i][1],2),a(mm['X2'][i][0],2),a(mm['X2'][i][1],2)] for i in range(3)]+[['Total',a(mm['X1'][3][0],2),a(mm['X1'][3][1],2),a(mm['X2'][3][0],2),a(mm['X2'][3][1],2)]],judul='Means X1 dan X2 menurut Y'),
  tab(['X3 layanan','Lambat','Normal','Cepat','Total'],[[l]+[f"{xt[i][j]} ({pc(xt[i][j]/sum(xt[i]))})" for j in range(3)]+[sum(xt[i])] for i,l in enumerate(['Reguler','Express'])],judul='Crosstabs X3 × Y'),
  tab(['Yang dicari','Angka','Artinya'],[['Kategori terbanyak','Normal 37,5%','Baseline akurasi 37,5%'],['Rasio imbalance',a(max(oc)/min(oc),2)+' : 1','Seimbang'],['X1','Turun dari Lambat ke Cepat','Diduga B X1 negatif'],['X3','Express lebih banyak Cepat','Diduga Express mendorong ke Cepat']],kiri=[2]),
  catat([f"Distribusi Y Lambat {oc[0]} ({pc(oc[0]/no)}), Normal {oc[1]} ({pc(oc[1]/no)}), Cepat {oc[2]} ({pc(oc[2]/no)}). Rasio {a(max(oc)/min(oc),2)} : 1 sehingga data seimbang.",
         f"Rata-rata X1 turun dari {a(mm['X1'][0][0],1)} (Lambat) ke {a(mm['X1'][2][0],1)} (Cepat). Layanan Express lebih banyak tiba Cepat ({pc(xt[1][2]/sum(xt[1]))}) dibanding Reguler ({pc(xt[0][2]/sum(xt[0]))})."])]})

B2.append({'id':'or-3','judul':'Uji independensi ketepatan waktu dan jenis layanan','meta':'Crosstabs, Chi-square',
 'kenapa':"<p>Uji independensi dipakai untuk prediktor kategorik X3. <span class=\"mark\">Klik dan cara membacanya persis sama dengan langkah 1.3</span>, hanya tabelnya 2 × 3.</p>",
 'blok':[soal_kirim([1]),
  ujicard('Uji independensi X3 jenis layanan dengan Y','Apakah ketepatan waktu bergantung pada jenis layanan?','Mengetahui hubungan jenis layanan dan ketepatan waktu.',
   'H0: jenis layanan dan ketepatan waktu saling bebas<br>H1: jenis layanan dan ketepatan waktu tidak saling bebas','α = 0,05',f"χ² = {a(xc['chi'])}, df = (2 − 1)(3 − 1) = 2",
   'χ²(0,05; 2) = 5,991, di Excel <code>=CHISQ.INV.RT(0.05,2)</code>','Tolak H0 jika χ² > χ²tabel atau Sig. < α',f"{a(xc['chi'])} > 5,991 dan Sig. < 0,001, jadi tolak H0",
   f"Ketepatan waktu bergantung pada jenis layanan. Cramer's V = {a(xc['V'])}, hubungan sedang."),
  tab(['Sel','Lambat','Normal','Cepat'],[['Reguler E']+[a(v,2) for v in xc['ex'][0]],['Express E']+[a(v,2) for v in xc['ex'][1]]],judul='Frekuensi harapan, semua di atas 5'),
  catat([f"χ² = {a(xc['chi'])}, df 2, Sig. < 0,001, tolak H0. Jenis layanan berhubungan dengan ketepatan waktu."])]})

pl=OR['pl']
par_rows=[['Threshold','[Y = 1] Lambat',a(th1['B']),a(th1['SE']),a(th1['W']),pv(th1['p'])],['','[Y = 2] Normal',a(th2['B']),a(th2['SE']),a(th2['W']),pv(th2['p'])],
          ['Location','X1',a(bX1['B'],4),a(bX1['SE'],4),a(bX1['W']),pv(bX1['p'])],['','X2',a(bX2['B'],4),a(bX2['SE'],4),a(bX2['W']),pv(bX2['p'])],
          ['','[X3=0] Reguler',a(bX3['B']),a(bX3['SE']),a(bX3['W']),pv(bX3['p'])],['','[X3=1] Express','0ª','','','']]
B2.append({'id':'or-4','judul':'Menjalankan regresi ordinal (PLUM)','meta':'Analyze > Regression > Ordinal',
 'kenapa':"<p>Satu kali OK di dialog Ordinal Regression sudah mengeluarkan semua tabel yang dibutuhkan, dari uji serentak sampai garis sejajar. <span class=\"mark\">Kuncinya ada di tombol Output, karena uji garis sejajar dan simpan peluang tidak tercentang bawaan</span>.</p>",
 'blok':[soal_kirim([2,3]),
  dialog('Ordinal Regression','Analyze > Regression > Ordinal',[
   {'l':'Dependent','daftar':['Y'],'a':'Respons ordinal, kode kecil ke besar mengikuti urutan Lambat, Normal, Cepat.'},
   {'l':'Factor(s)','daftar':['X3'],'a':'Prediktor kategorik. Referensinya kategori terakhir (Express, kode 1), jadi muncul koefisien [X3=0] Reguler.'},
   {'l':'Covariate(s)','daftar':['X1','X2'],'a':'Prediktor numerik.'}],['OK','Paste','Reset','Cancel','Help']),
  dialog('Ordinal Regression: Output','tombol Output...',[
   {'seksi':'Display'},{'cek':True,'l':'Goodness of fit statistics','a':'Pearson dan Deviance.'},{'cek':True,'l':'Summary statistics','a':'Pseudo R-Square.'},{'cek':True,'l':'Parameter estimates'},
   {'cek':True,'l':'Test of parallel lines','a':'Uji asumsi proportional odds. Tidak tercentang bawaan.'},
   {'seksi':'Saved Variables'},{'cek':True,'l':'Estimated response probabilities','a':'EST1_1, EST2_1, EST3_1 untuk evaluasi dan prediksi.'},{'cek':True,'l':'Predicted category','a':'PRE_1.'}],['Continue','Cancel','Help']),
  kartu('Tombol lain',ul(['<b>Options</b> dibiarkan bawaan, Link = Logit.','<b>Location</b> dibiarkan Main effects.'])),
  tab(['','Parameter','Estimate','Std. Error','Wald','Sig.'],par_rows,judul='Parameter Estimates (Link function Logit)'),
  kartu('Output lain yang muncul',ul(['Model Fitting Information, untuk uji serentak (langkah 2.5).','Goodness-of-Fit, Pseudo R-Square, Test of Parallel Lines (langkah 2.7).','Peringatan "There are 400 (66,7%) cells (i.e., dependent variable levels by combinations of predictor values) with zero frequencies" muncul karena X1 dan X2 kontinu. Ini wajar.'])),
  jebak(['PLUM <b>tidak menampilkan Exp(B)</b>. OR dihitung sendiri dengan <code>=EXP(B)</code> di Excel atau kalkulator.','Kalau X3 dimasukkan ke Covariate, koefisiennya jadi +1,508 untuk Express dan threshold bergeser, tetapi peluang prediksinya sama persis. Ikuti petunjuk soal soal mana yang dijadikan referensi.']),
  bawa('estimasi',['Parameter','Estimate'],[['θ1',mark(a(th1['B'],4))],['θ2',mark(a(th2['B'],4))],['X1',mark(a(bX1['B'],6))],['X2',mark(a(bX2['B'],6))],['[X3=0] Reguler',mark(a(bX3['B'],4))]])]})

B2.append({'id':'or-5','judul':'Uji serentak model ordinal','meta':'Model Fitting Information',
 'kenapa':"<p>Uji serentak ordinal sama dengan multinomial, bedanya di df. <span class=\"mark\">Karena hanya ada satu set koefisien, df = banyak koefisien slope, tidak dikali J − 1</span>.</p>",
 'blok':[soal_kirim([2]),
  tab(['Model','−2 Log Likelihood','Chi-Square','df','Sig.'],[['Intercept Only',a(OR['m2ll0']),'','',''],['Final',a(OR['m2ll1']),a(OR['G']),3,'< 0,001']],judul='Model Fitting Information'),
  ujicard('Uji serentak','Apakah X1, X2, dan X3 bersama-sama berpengaruh terhadap ketepatan waktu?','Menguji signifikansi model secara keseluruhan.','H0: β1 = β2 = β3 = 0<br>H1: minimal ada satu βk ≠ 0','α = 0,05',
   f"G = {a(OR['m2ll0'])} − {a(OR['m2ll1'])} = {a(OR['G'])}, df = 3",f"χ²(0,05; 3) = {a(OR['chikrit'])}, di Excel <code>=CHISQ.INV.RT(0.05,3)</code>",'Tolak H0 jika G > χ²tabel atau Sig. < α',
   f"{a(OR['G'])} > {a(OR['chikrit'])} dan Sig. < 0,001, jadi tolak H0",'Minimal ada satu prediktor yang berpengaruh terhadap ketepatan waktu pengiriman.'),
  catat([f"G = {a(OR['G'])} > χ²(0,05; 3) = {a(OR['chikrit'])} (Sig. < 0,001), tolak H0."])]})

B2.append({'id':'or-6','judul':'Uji parsial Wald','meta':'Parameter Estimates, baris Location',
 'kenapa':"<p>Di ordinal, satu prediktor numerik atau satu dummy hanya punya satu koefisien. <span class=\"mark\">Uji parsial cukup dari Wald di baris Location</span>. Baris Threshold tidak diuji untuk memilih prediktor.</p>",
 'blok':[soal_kirim([2]),
  bawa('estimasi',['Parameter','Estimate','Std. Error'],[['X1',a(bX1['B'],6),a(bX1['SE'],6)],['X2',a(bX2['B'],6),a(bX2['SE'],6)],['[X3=0] Reguler',a(bX3['B'],4),a(bX3['SE'],4)]],dari=True),
  ujicard('Uji Wald X2','Apakah X2 berpengaruh terhadap ketepatan waktu?','Menguji koefisien X2.','H0: β2 = 0<br>H1: β2 ≠ 0','α = 0,05',
   f"W = ({a(bX2['B'],6)}/{a(bX2['SE'],6)})² = {a(bX2['W'])}",'χ²(0,05; 1) = 3,841','Tolak H0 jika W > 3,841 atau Sig. < α',f"{a(bX2['W'])} > 3,841 dan Sig. {a(bX2['p'])} < 0,05, jadi tolak H0",'X2 berpengaruh terhadap ketepatan waktu pengiriman.'),
  tab(['Prediktor','Wald','Sig.','Keputusan'],[['X1',a(bX1['W']),pv(bX1['p']),'Tolak H0'],['X2',a(bX2['W']),pv(bX2['p']),'Tolak H0'],['[X3=0] Reguler',a(bX3['W']),pv(bX3['p']),'Tolak H0']],judul='Ringkasan'),
  catat(['Ketiga prediktor signifikan (Sig. < 0,05), jadi model terbaik memuat X1, X2, dan X3. Tidak ada prediktor yang dikeluarkan.']),
  jebak(['Kalau ada prediktor tidak signifikan, keluarkan satu per satu mulai dari Sig. terbesar, lalu jalankan ulang PLUM.','Untuk faktor lebih dari dua kategori, keputusan prediktor tidak bisa dari satu dummy. Bandingkan −2LL model dengan dan tanpa faktor itu.'])]})

B2.append({'id':'or-7','judul':'Kesesuaian model, pseudo R², dan uji garis sejajar','meta':'Goodness-of-Fit, Pseudo R-Square, Test of Parallel Lines',
 'kenapa':"<p>Uji garis sejajar adalah uji khas ordinal. <span class=\"mark\">Model ordinal hanya sah kalau pengaruh prediktor sama besar di batas Lambat|Normal dan batas Normal|Cepat</span>. SPSS membandingkan model ordinal dengan model umum yang koefisiennya boleh berbeda di tiap batas.</p>",
 'blok':[soal_kirim([3]),
  tab(['Statistik','Chi-Square','df','Sig.'],[['Pearson',a(OR['pearson'][0]),OR['pearson'][1],a(OR['pearson'][2])],['Deviance',a(OR['deviance'][0]),OR['deviance'][1],a(OR['deviance'][2])]],judul='Goodness-of-Fit'),
  tab(['Ukuran','Nilai'],[['Cox and Snell',a(OR['cs'])],['Nagelkerke',a(OR['nag'])],['McFadden',a(OR['mcf'])]],judul='Pseudo R-Square'),
  tab(['Model','−2 Log Likelihood','Chi-Square','df','Sig.'],[['Null Hypothesis',a(OR['m2ll1']),'','',''],['General',a(pl['m2ll_gen']),a(pl['chi']),3,a(pl['p'])]],judul='Test of Parallel Lines'),
  rumus(r"\chi^2_{PL}=(-2\ln L_{\text{ordinal}})-(-2\ln L_{\text{umum}})=%s-%s=%s,\qquad df=(J-2)\times p=1\times3=3"%(a(OR['m2ll1']),a(pl['m2ll_gen']),a(pl['chi'])),judul='Statistik uji garis sejajar'),
  ujicard('Uji garis sejajar (proportional odds)','Apakah koefisien prediktor sama di semua batas kategori?','Memeriksa asumsi utama regresi logistik ordinal.',
   'H0: koefisien sama di semua batas (asumsi terpenuhi)<br>H1: koefisien berbeda antarbatas','α = 0,05',f"χ² = {a(pl['chi'])}, df = 3",f"χ²(0,05; 3) = {a(pl['chikrit'])}",
   'Tolak H0 jika χ² > χ²tabel atau Sig. < α',f"{a(pl['chi'])} < {a(pl['chikrit'])} dan Sig. {a(pl['p'])} > 0,05, jadi gagal tolak H0",
   'Asumsi garis sejajar terpenuhi, sehingga model logistik ordinal layak dipakai.'),
  ujicard('Uji kesesuaian model','Apakah model sesuai dengan data?','Menilai kecocokan model.','H0: model sesuai<br>H1: model tidak sesuai','α = 0,05',
   f"Pearson = {a(OR['pearson'][0])}, Deviance = {a(OR['deviance'][0])}, df = {OR['deviance'][1]}",'χ²(0,05; 395) ≈ 442,3','Tolak H0 jika Sig. < α',
   f"Pearson Sig. {a(OR['pearson'][2])} dan Deviance Sig. {a(OR['deviance'][2])} > 0,05, gagal tolak H0",'Model sesuai dengan data. Karena prediktor kontinu membuat banyak sel kosong, hasil ini dibaca bersama pseudo R².'),
  catat([f"Garis sejajar χ² = {a(pl['chi'])}, Sig. {a(pl['p'])} > 0,05, asumsi proportional odds terpenuhi.",f"Pearson Sig. {a(OR['pearson'][2])} dan Deviance Sig. {a(OR['deviance'][2])}, model sesuai. Nagelkerke R² = {a(OR['nag'])}."]),
  jebak(['Uji garis sejajar dan uji kesesuaian sama-sama berharap <b>gagal tolak H0</b>.','df garis sejajar = (J − 2) × p, dengan p banyak koefisien slope. Untuk 3 kategori, df = p.','Kalau asumsi dilanggar, alternatifnya model partial proportional odds atau multinomial.'])]})
