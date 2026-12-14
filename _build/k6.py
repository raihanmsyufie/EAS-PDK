ob=OR['baru']; o1o=OR['obs1']
B2.append({'id':'or-8','judul':'Model logit kumulatif dan interpretasi odds ratio','meta':'OR berlaku untuk semua batas kategori',
 'kenapa':"<p>Karena asumsi garis sejajar terpenuhi, satu OR berlaku untuk dua batas sekaligus. <span class=\"mark\">Exp(B) dibaca sebagai odds berada di kategori yang lebih tinggi (lebih cepat)</span> setiap kenaikan satu satuan prediktor.</p>",
 'blok':[soal_kirim([4]),
  rumus(r"\begin{aligned}\text{logit}\,P(Y\le1)&=%s-(%sX_1%sX_2%sX_{3(0)})\\ \text{logit}\,P(Y\le2)&=%s-(%sX_1%sX_2%sX_{3(0)})\end{aligned}"%(
    a(th1['B']),a(bX1['B'],4),a(bX2['B'],4),a(bX3['B']),a(th2['B']),a(bX1['B'],4),a(bX2['B'],4),a(bX3['B'])),
    [[r'X_{3(0)}','1 kalau layanan Reguler, 0 kalau Express'],[r'P(Y\le1)','peluang Lambat'],[r'P(Y\le2)','peluang Lambat atau Normal']],'Model akhir'),
  tab(['Prediktor','B','Exp(B)','Interpretasi'],[
   ['X1',a(bX1['B'],4),a(bX1['OR']),f"Tiap kenaikan 1 satuan X1, odds pengiriman berada di kategori lebih cepat menjadi {a(bX1['OR'])} kali (turun {a((1-bX1['OR'])*100,1)}%). X1 makin besar, pengiriman cenderung lebih lambat"],
   ['X2',a(bX2['B'],4),a(bX2['OR']),f"Tiap kenaikan 1 satuan X2, odds berada di kategori lebih cepat menjadi {a(bX2['OR'])} kali"],
   ['[X3=0] Reguler',a(bX3['B']),a(bX3['OR']),f"Odds layanan Reguler berada di kategori lebih cepat {a(bX3['OR'])} kali odds layanan Express. Dibalik, Express punya odds {a(1/bX3['OR'])} kali Reguler"]],kiri=[3],judul='Interpretasi odds ratio'),
  rumus(r"OR_{\text{Express vs Reguler}}=\frac{1}{e^{%s}}=e^{%s}=%s"%(a(bX3['B']),a(-bX3['B']),a(1/bX3['OR'])),judul='Membalik referensi'),
  catat([f"Express mendorong pengiriman ke kategori lebih cepat, odds-nya {a(1/bX3['OR'])} kali layanan Reguler.",f"X1 dan X2 yang makin besar menurunkan odds pengiriman tiba lebih cepat (OR {a(bX1['OR'])} dan {a(bX2['OR'])})."]),
  jebak(['Arah OR ordinal mengikuti tanda minus SPSS. B negatif berarti cenderung ke kategori rendah (Lambat).','Threshold tidak punya interpretasi OR. Threshold hanya titik potong.']),
  lat([{'q':'Berapa OR berada di kategori lebih cepat untuk kenaikan X1 sebesar 10 satuan?','k':round(math.exp(10*bX1['B']),3),'tol':0.003,'jw':f"e<sup>10 × ({a(bX1['B'],6)})</sup> = {a(math.exp(10*bX1['B']))}."}])]})

rowsO=[]
rowsO.append(['3',C('θ1 (batas 1 | 2)',tx=1),C(x6(th1['B']),hl=1),'','',''])
rowsO.append(['4',C('θ2 (batas 2 | 3)',tx=1),C(x6(th2['B']),hl=1),'','',''])
rowsO.append(['gap'])
rowsO.append(['11',C('Suku',b=1),C('B',b=1),C('Exp(B)',b=1),C('Nilai X',b=1),C('B × X',b=1)])
for i,(l,p,xv) in enumerate([('X1',bX1,60),('X2',bX2,5),('[X3=0] Reguler',bX3,0)]):
    r=12+i
    rowsO.append([str(r),C(l,tx=1),x6(p['B']),C(xl(p['OR']),f=f'=EXP(C{r})',k='OR = e pangkat B. PLUM tidak menampilkannya, jadi dihitung di sini.'),C(str(xv),hl=1),C(x6(p['B']*xv),f=f'=C{r}*E{r}',k='Sumbangan suku ini ke η.')])
rowsO.append(['gap'])
rowsO.append(['18',C('η = Σ B × X',b=1),'','','',C(x6(ob['eta']),f='=SUM(F12:F17)',b=1,k='η, bagian yang dikurangkan dari tiap θ.')])
rowsO.append(['gap'])
for r,lab,val,f,k in [(22,'Logit kumulatif 1',ob['a'][0],'=C4-F18','θ1 − η. C4 berisi θ1 di blok Parameter.'),(23,'Logit kumulatif 2',ob['a'][1],'=C5-F18','θ2 − η.'),
    (24,'P(Y ≤ 1)',ob['C'][0],'=1/(1+EXP(-C22))','Fungsi logistik dari logit kumulatif 1.'),(25,'P(Y ≤ 2)',ob['C'][1],'=1/(1+EXP(-C23))','Fungsi logistik dari logit kumulatif 2.'),
    (26,'P(Lambat)',ob['p'][0],'=C24','Kategori pertama = peluang kumulatif pertama.'),(27,'P(Normal)',ob['p'][1],'=C25-C24','Kategori tengah = selisih dua kumulatif.'),(28,'P(Cepat)',ob['p'][2],'=1-C25','Kategori terakhir = 1 dikurangi kumulatif terakhir.')]:
    rowsO.append([str(r),C(lab,tx=1),C(f"{val:.4f}",f=f,k=k),'','',''])
rowsO.append(['29',C('Prediksi',b=1),C('Cepat',f='=INDEX(C6:C8,MATCH(MAX(C26:C28),C26:C28,0))',b=1,k='Kategori dengan peluang terbesar.'),'','',''])
B2.append({'id':'or-9','judul':'Prediksi peluang dan kategori, manual dan Excel','meta':'Peluang kumulatif lalu selisihnya',
 'kenapa':"<p>Prediksi ordinal dua tahap. <span class=\"mark\">Hitung dulu dua peluang kumulatif dari θ − η, lalu peluang tiap kategori adalah selisihnya</span>. Kategori dengan peluang terbesar jadi prediksi.</p>",
 'blok':[soal_kirim([5]),
  bawa('estimasi',['Parameter','Estimate'],[['θ1',a(th1['B'],6)],['θ2',a(th2['B'],6)],['X1',a(bX1['B'],6)],['X2',a(bX2['B'],6)],['[X3=0] Reguler',a(bX3['B'],6)]],dari=True),
  rumus(r"\begin{aligned}\hat\eta&=%s(60)+(%s)(5)+(%s)(0)=%s\\ \text{logit}_1&=\theta_1-\hat\eta=%s-(%s)=%s\\ \text{logit}_2&=\theta_2-\hat\eta=%s-(%s)=%s\\ P(Y\le1)&=\frac{1}{1+e^{%s}}=%s,\qquad P(Y\le2)=\frac{1}{1+e^{%s}}=%s\\ P(\text{Lambat})&=%s,\quad P(\text{Normal})=%s-%s=%s,\quad P(\text{Cepat})=1-%s=%s\end{aligned}"%(
    a(bX1['B'],6),a(bX2['B'],6),a(bX3['B'],4),a(ob['eta'],4),a(th1['B'],4),a(ob['eta'],4),a(ob['a'][0],4),a(th2['B'],4),a(ob['eta'],4),a(ob['a'][1],4),
    a(-ob['a'][0],4),a(ob['C'][0],4),a(-ob['a'][1],4),a(ob['C'][1],4),a(ob['p'][0],4),a(ob['C'][1],4),a(ob['C'][0],4),a(ob['p'][1],4),a(ob['C'][1],4),a(ob['p'][2],4)),judul='Hitung manual (Express, jadi dummy Reguler = 0)'),
  sheet(['B','C','D','E','F'],rowsO,judul='Sheet Prediksi Ordinal di template',tabs=['K2','K3','K4','K5','Prediksi Multinom','Prediksi Ordinal','Biner'],aktif='Prediksi Ordinal',cat='C3 dan C4 diisi θ dari baris Threshold, C12 ke bawah diisi B dari baris Location, E12 ke bawah diisi nilai X.'),
  tab(['Cek dengan data','X1','X2','X3','η','P Lambat','P Normal','P Cepat','EST SPSS'],[['Observasi ke-1',fnum(o1o['X1']),fnum(o1o['X2']),'Reguler',a(o1o['eta'],4),a(o1o['p'][0],4),a(o1o['p'][1],4),a(o1o['p'][2],4),f"{a(o1o['EST'][0],4)}; {a(o1o['EST'][1],4)}; {a(o1o['EST'][2],4)}"]],judul='Hasil sama dengan kolom EST yang disimpan PLUM'),
  catat([f"Untuk X1 = 60, X2 = 5, Express, P(Lambat) = {a(ob['p'][0],4)}, P(Normal) = {a(ob['p'][1],4)}, P(Cepat) = {a(ob['p'][2],4)}. Pengiriman diprediksi Cepat."]),
  jebak(['Observasi Reguler, dummy [X3=0] = 1 sehingga η ikut dikurangi 1,508. Observasi Express, dummy = 0.','Hitung θ − η, bukan θ + η.','P(Y ≤ 2) sudah memuat Lambat. Peluang Normal adalah selisihnya.']),
  lat([{'q':'Hitung P(Cepat) untuk X1 = 100, X2 = 10, layanan Reguler (empat desimal).','k':round(1-1/(1+math.exp(-(th2['B']-(bX1['B']*100+bX2['B']*10+bX3['B'])))),4),'tol':0.0006,
       'jw':f"η = {a(bX1['B']*100+bX2['B']*10+bX3['B'],4)}, logit₂ = {a(th2['B']-(bX1['B']*100+bX2['B']*10+bX3['B']),4)}, P(Y ≤ 2) = {a(1/(1+math.exp(-(th2['B']-(bX1['B']*100+bX2['B']*10+bX3['B'])))),4)}, jadi P(Cepat) = {a(1-1/(1+math.exp(-(th2['B']-(bX1['B']*100+bX2['B']*10+bX3['B'])))),4)}."}]),
  bawa('evaluasi',['Kolom','Isi','Dipakai di'],[['Y','kode aktual 1, 2, 3','Babak 3'],['EST1_1, EST2_1, EST3_1',mark('peluang Lambat, Normal, Cepat'),'Confusion matrix, threshold, ROC'],['PRE_1','prediksi kategori','Confusion matrix']]),
  rangkum(['Ordinal memodelkan P(Y ≤ j) = θj − η dengan satu set koefisien.','df uji serentak = banyak slope.','Uji garis sejajar wajib, diharapkan gagal tolak H0.','PLUM tidak menampilkan Exp(B), hitung sendiri.','Peluang kategori = selisih peluang kumulatif berurutan.'])]})
