kb={lab:{x['v']:x['B'] for x in MA['tab'][lab]} for lab in ['Kereta','Kapal']}
bz=MN['baru']; o1=MN['obs1']
def C(v,f=None,k=None,**kw):
    d={'v':v}
    if f: d['f']=f
    if k: d['k']=k
    d.update(kw); return d
def x6(v): return f"{(0.0 if abs(v)<5e-7 else v):.6f}"
rowsS=[]
rowsS.append(['8',C('Koefisien dan nilai X observasi',b=1,tx=1),'','','','','','',''])
rowsS.append(['9',C('Suku',b=1),C('B logit 1',b=1),C('B logit 2',b=1),C('Exp(B) 1',b=1),C('Exp(B) 2',b=1),C('Nilai X',b=1),C('B1 × X',b=1),C('B2 × X',b=1)])
labs=[('Intercept','Intercept',1),('X1 Jarak','X1',500),('[X2=0] Mudah Rusak','X2=0',0),('[X2=1] Curah','X2=1',1),('[X3=0] Mendesak','X3=0',1)]
for i,(l,v,xv) in enumerate(labs):
    r=10+i; b1=kb['Kereta'][v]; b2=kb['Kapal'][v]
    rowsS.append([str(r),C(l,tx=1),x6(b1),x6(b2),
      C('-') if i==0 else C(xl(math.exp(b1)),f=f'=EXP(C{r})',k='Odds ratio = e pangkat B.'),C('-') if i==0 else C(xl(math.exp(b2)),f=f'=EXP(D{r})',k='Odds ratio logit 2.'),
      C(str(xv),hl=1),C(x6(b1*xv),f=f'=C{r}*G{r}',k='Sumbangan suku ini ke η1.'),C(x6(b2*xv),f=f'=D{r}*G{r}',k='Sumbangan suku ini ke η2.')])
rowsS.append(['gap'])
rowsS.append(['18',C('η (jumlah)',b=1),'','','','','',C(x6(bz['eta'][0]),f='=SUM(H10:H17)',b=1,k='η1 = jumlah B × X logit Kereta vs Truk.'),C(x6(bz['eta'][1]),f='=SUM(I10:I17)',b=1,k='η2 = jumlah B × X logit Kapal vs Truk.')])
e1,e2=math.exp(bz['eta'][0]),math.exp(bz['eta'][1]); den=1+e1+e2
rowsS.append(['gap'])
for r,lab,val,f,k in [(22,'exp(η1)',e1,'=EXP(H18)','e pangkat η1.'),(23,'exp(η2)',e2,'=EXP(I18)','e pangkat η2.'),(24,'Penyebut',den,'=1+C22+C23','1 + exp(η1) + exp(η2), sama untuk semua kategori.'),
    (25,'P(Kereta)',e1/den,'=C22/C24','Kategori non-referensi = exp(η) dibagi penyebut.'),(26,'P(Kapal)',e2/den,'=C23/C24','Kategori non-referensi kedua.'),(27,'P(Truk)',1/den,'=1/C24','Kategori referensi = 1 dibagi penyebut.')]:
    rowsS.append([str(r),C(lab,tx=1),C(f"{val:.4f}",f=f,k=k),'','','','','',''])
rowsS.append(['29',C('Prediksi',b=1),C('Kapal',f='=INDEX(C4:C6,MATCH(MAX(C25:C27),C25:C27,0))',b=1,k='Kategori dengan peluang terbesar. C4:C6 berisi nama Kereta, Kapal, Truk di blok Parameter.'),'','','','','',''])
B1.append({'id':'mn-9','judul':'Prediksi peluang dan kategori, manual dan Excel','meta':'Substitusi B ke model, lalu softmax',
 'kenapa':"<p>Model multinomial menghasilkan dua logit, tetapi soal biasanya meminta peluang tiga moda. <span class=\"mark\">Peluang didapat dengan memasukkan kedua logit ke rumus yang penyebutnya sama, yaitu 1 + e<sup>η1</sup> + e<sup>η2</sup></span>. Kategori dengan peluang terbesar menjadi prediksi.</p>",
 'blok':[soal_moda([6]),
  bawa('koefisien model akhir',['Suku','B Kereta vs Truk','B Kapal vs Truk'],[[l,a(kb['Kereta'][v],6),a(kb['Kapal'][v],6)] for l,v,_ in labs],dari=True),
  kartu('Isi X untuk observasi baru',ul(['Intercept selalu 1.','X1 = 500 (jarak km).','Barang curah, jadi dummy [X2=0] Mudah Rusak = 0 dan [X2=1] Curah = 1.','Urgensi mendesak, jadi dummy [X3=0] Mendesak = 1.'])),
  rumus(r"\begin{aligned}\hat\eta_1&=%s+%s(500)+%s(0)+%s(1)%s(1)=%s\\ \hat\eta_2&=%s+%s(500)%s(0)+%s(1)%s(1)=%s\\ \text{Penyebut}&=1+e^{%s}+e^{%s}=1+%s+%s=%s\\ P(\text{Kereta})&=%s/%s=%s\\ P(\text{Kapal})&=%s/%s=%s\\ P(\text{Truk})&=1/%s=%s\end{aligned}"%(
    a(kb['Kereta']['Intercept'],4),a(kb['Kereta']['X1'],6),a(kb['Kereta']['X2=0'],4),a(kb['Kereta']['X2=1'],4),a(kb['Kereta']['X3=0'],4),a(bz['eta'][0],4),
    a(kb['Kapal']['Intercept'],4),a(kb['Kapal']['X1'],6),a(kb['Kapal']['X2=0'],4),a(kb['Kapal']['X2=1'],4),a(kb['Kapal']['X3=0'],4),a(bz['eta'][1],4),
    a(bz['eta'][0],4),a(bz['eta'][1],4),a(e1,4),a(e2,4),a(den,4),a(e1,4),a(den,4),a(bz['p'][0],4),a(e2,4),a(den,4),a(bz['p'][1],4),a(den,4),a(bz['p'][2],4)),judul='Hitung manual'),
  sheet(['B','C','D','E','F','G','H','I'],rowsS,judul='Sheet Prediksi Multinom di template',tabs=['K2','K3','K4','K5','Prediksi Multinom','Prediksi Ordinal','Biner'],aktif='Prediksi Multinom',
        cat='Kolom C dan D diisi B dari Parameter Estimates, kolom G diisi nilai X. H10 diisi <code>=C10*G10</code> lalu ditarik sampai I17. Baris kosong 15 sampai 17 disediakan untuk prediktor tambahan.'),
  tab(['Cek dengan data','X1','X2','X3','η1','η2','P Kereta','P Kapal','P Truk','EST SPSS'],[['Observasi ke-1',fnum(o1['X1']),'Umum','Mendesak',a(o1['eta'][0]),a(o1['eta'][1]),a(o1['p'][0],4),a(o1['p'][1],4),a(o1['p'][2],4),f"{a(o1['EST'][0],4)}; {a(o1['EST'][1],4)}; {a(o1['EST'][2],4)}"]],judul='Hasil hitungan sama dengan kolom EST yang disimpan SPSS'),
  catat([f"Pengiriman 500 km, barang curah, mendesak, P(Kereta) = {a(bz['p'][0],4)}, P(Kapal) = {a(bz['p'][1],4)}, P(Truk) = {a(bz['p'][2],4)}. Peluang terbesar Kapal, jadi diprediksi memakai Kapal."]),
  jebak(['Barang umum adalah referensi X2, jadi untuk barang umum kedua dummy X2 bernilai 0.','Jumlah tiga peluang harus 1. Kalau tidak, ada B atau dummy yang salah isi.','Pakai B lengkap (klik dua kali sel). Dengan B jarak .004 dan .005 hasilnya meleset jauh karena dikali 500.']),
  lat([{'q':'Hitung P(Truk) untuk pengiriman 200 km, barang umum, urgensi reguler (empat desimal).','k':round(1/(1+math.exp(kb['Kereta']['Intercept']+kb['Kereta']['X1']*200)+math.exp(kb['Kapal']['Intercept']+kb['Kapal']['X1']*200)),4),'tol':0.0006,
       'jw':f"η1 = {a(kb['Kereta']['Intercept']+kb['Kereta']['X1']*200,4)}, η2 = {a(kb['Kapal']['Intercept']+kb['Kapal']['X1']*200,4)}, P(Truk) = 1/(1 + e<sup>η1</sup> + e<sup>η2</sup>) = {a(1/(1+math.exp(kb['Kereta']['Intercept']+kb['Kereta']['X1']*200)+math.exp(kb['Kapal']['Intercept']+kb['Kapal']['X1']*200)),4)}."}])]})

B1.append({'id':'mn-10','judul':'Simpan peluang dan klasifikasi untuk evaluasi','meta':'Save, Classification table',
 'kenapa':"<p>Evaluasi model butuh peluang tiap kategori untuk setiap observasi. <span class=\"mark\">Tombol Save di NOMREG menulis EST1_1, EST2_1, EST3_1, dan PRE_1 ke Data View</span>, lalu keempat kolom itu yang disalin ke Excel di babak 3.</p>",
 'blok':[soal_moda([7]),
  dialog('Multinomial Logistic Regression: Save','tombol Save...',[
   {'cek':True,'l':'Estimated response probabilities','a':'Membuat EST1_1 (Kereta), EST2_1 (Kapal), EST3_1 (Truk), urut sesuai kode Y.'},
   {'cek':True,'l':'Predicted category','a':'PRE_1, kategori dengan peluang terbesar.'},
   {'cek':False,'l':'Predicted category probability'},{'cek':False,'l':'Actual category probability'}],['Continue','Cancel','Help']),
  tab(['Observed','Kereta','Kapal','Truk','Percent Correct'],[['Kereta','67','59','32','42,4%'],['Kapal','19','135','23','76,3%'],['Truk','23','27','65','56,5%'],['Overall Percentage','24,2%','49,1%','26,7%','59,3%']],judul='Classification (NOMREG)'),
  kartu('Cara membawa ke Excel',ol(['Di Data View, blok kolom Y_Moda, lalu tahan Ctrl dan blok EST1_1, EST2_1, EST3_1.','Ctrl+C, buka template sheet K3, klik B14, Ctrl+V.','Isi C4:C6 dengan kode 0, 1, 2 dan C7:C9 dengan Kereta, Kapal, Truk.','Semua tabel evaluasi di kanan langsung terisi. Hasilnya dibahas di langkah 3.8.'])),
  bawa('evaluasi',['Kolom','Isi','Dipakai di'],[['Y_Moda','kode aktual 0, 1, 2','Y ke- di template'],['EST1_1, EST2_1, EST3_1',mark('peluang Kereta, Kapal, Truk'),'Confusion matrix, threshold, ROC'],['Classification table','akurasi 59,3%','Cek hasil template']]),
  rangkum(['Multinomial dipakai untuk respons nominal lebih dari dua kategori, membentuk K − 1 logit terhadap kategori referensi.','Prediktor dipilih lewat uji likelihood ratio, Wald hanya membaca koefisien per logit.','Pearson dan Deviance tidak diandalkan kalau ada prediktor kontinu, baca pseudo R² dan evaluasi.','OR dibaca terhadap kategori referensi respons dan prediktor.','Peluang = e<sup>η</sup>/(1 + Σe<sup>η</sup>), referensi 1/(1 + Σe<sup>η</sup>).'])]})
