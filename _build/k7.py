# ================= BABAK 3 EVALUASI =================
B3=[]
CMo=EVo['CM']; per=EVo['per']; ag=EVo['agg']; thr=EVo['thr']
def cmrows(CM,nm):
    rows=[[nm[i]]+[str(CM[i][j]) for j in range(3)]+[str(sum(CM[i]))] for i in range(3)]
    rows.append(['Total']+[str(sum(CM[i][j] for i in range(3))) for j in range(3)]+[str(sum(map(sum,CM)))])
    return rows
# sheet data dan confusion
P=OR['P']; D=OR['data']
def drow(i):
    r=14+i; e=r; y=int(D[i][0]); p=P[i]; pk=p.index(max(p))+1
    return [str(r),str(y),f"{p[0]:.6f}",f"{p[1]:.6f}",f"{p[2]:.6f}",
      C(str(y),f=f'=IF(B{r}="","",MATCH(B{r},$C$4:$C$6,0))',k='Posisi kode Y di daftar kode C4:C6. Kode 1, 2, 3 jadi 1, 2, 3. Untuk data moda kode 0, 1, 2 juga jadi 1, 2, 3.'),
      C(str(pk),f=f'=IF(B{r}="","",MATCH(MAX(C{r}:E{r}),C{r}:E{r},0))',k='Posisi peluang terbesar di antara EST1 sampai EST3, sama dengan PRE_1.'),
      C(oY[pk-1],f=f'=IF(B{r}="","",INDEX($C$7:$C$9,G{r}))',k='Nama kategori prediksi.'),
      C('1' if y==pk else '0',f=f'=IF(B{r}="","",IF(F{r}=G{r},1,0))',k='1 kalau tebakan benar. Jumlah kolom ini dibagi n = accuracy.'),
      C(f"{p[y-1]:.6f}",f=f'=IF(B{r}="","",INDEX(C{r}:E{r},F{r}))',k='Peluang yang diberikan model ke kategori aktual, bahan log loss.')]
rowsD=[['12',C('Data (tempel Y dan EST dari SPSS ke kolom B sampai E)',b=1,tx=1)]+['']*8,
       ['13']+[C(h,b=1) for h in ['Y (kode)','EST1','EST2','EST3','Y ke-','Prediksi ke-','Prediksi','Benar','p aktual']]]+[drow(i) for i in range(4)]+[['gap']]
def cmsheet():
    rows=[['2',C('Confusion matrix',b=1,tx=1),'','','',''],['3',C('Aktual \\ Prediksi',b=1),C('Lambat',b=1),C('Normal',b=1),C('Cepat',b=1),C('Total',b=1)]]
    for a_ in range(3):
        r=4+a_; cells=[str(r),C(oY[a_],b=1)]
        for b_ in range(3):
            cells.append(C(str(CMo[a_][b_]),f=f'=COUNTIFS($F$14:$F$2013,{a_+1},$G$14:$G$2013,{b_+1})',k=f'Banyak observasi dengan Y ke-{a_+1} ({oY[a_]}) dan prediksi ke-{b_+1} ({oY[b_]}).',hl=1 if a_==b_ else 0))
        cells.append(C(str(sum(CMo[a_])),f=f'=SUM(Q{r}:S{r})',k='Total baris = banyak aktual kategori ini.'))
        rows.append(cells)
    rows.append(['7',C('Total',b=1)]+[C(str(sum(CMo[i][j] for i in range(3))),f=f'=SUM({c}4:{c}6)',b=1,k='Total kolom = banyak prediksi kategori ini.') for j,c in enumerate('QRS')]+[C('200',f='=SUM(T4:T6)',b=1)])
    return rows
B3.append({'id':'ev-1','judul':'Confusion matrix 3×3 dan TP, FN, FP, TN tiap kategori','meta':'Babak 3 · evaluasi multiclass · data pengiriman',
 'kenapa':"<p>Evaluasi dimulai dari tabel silang kategori aktual dan kategori prediksi. <span class=\"mark\">Untuk tiap kategori, tabel 3×3 dipecah jadi tabel 2×2 dengan kategori itu sebagai positif dan dua kategori lain sebagai negatif</span>. Cara ini disebut one-vs-rest.</p>",
 'blok':[soal_kirim([6]),
  bawa('model ordinal',['Kolom','Isi'],[['Y','kode aktual 1, 2, 3'],['EST1_1, EST2_1, EST3_1','peluang Lambat, Normal, Cepat'],['PRE_1',mark('kategori dengan peluang terbesar')]],dari=True),
  dialog('Crosstabs','Analyze > Descriptive Statistics > Crosstabs',[{'l':'Row(s)','daftar':['Y'],'a':'Kategori aktual di baris.'},{'l':'Column(s)','daftar':['PRE_1 (Predicted Response Category)'],'a':'Kategori prediksi di kolom. Hasilnya confusion matrix. PLUM tidak punya classification table, jadi tabel ini dibuat lewat Crosstabs.'}]),
  tab(['Aktual \\ Prediksi','Lambat','Normal','Cepat','Total'],cmrows(CMo,oY),judul='Confusion matrix model ordinal'),
  tab(['Kategori','TP','FN (sisa baris)','FP (sisa kolom)','TN (sisanya)'],[[p['kelas'],p['TP'],p['FN'],p['FP'],p['TN']] for p in per],judul='Identifikasi TP, FN, FP, TN'),
  rumus(r"\begin{aligned}TP_{\text{Lambat}}&=35\\ FN_{\text{Lambat}}&=25+2=27\\ FP_{\text{Lambat}}&=20+4=24\\ TN_{\text{Lambat}}&=200-35-27-24=114\end{aligned}",judul='Contoh kategori Lambat'),
  sheet(['B','C','D','E','F','G','H','I','J'],rowsD,judul='Sheet Evaluasi, bagian data',tabs=['Evaluasi','Prediksi Multinom','Prediksi Ordinal','Biner'],aktif='Evaluasi',cat='F14 sampai J14 diisi sekali lalu ditarik sampai baris 2013. Bagian <code>IF(B14="","",…)</code> membuat baris kosong tidak ikut dihitung.'),
  sheet(['P','Q','R','S','T'],cmsheet(),judul='Sheet Evaluasi, confusion matrix',cat='Diagonal (warna) adalah prediksi benar. Satu rumus COUNTIFS per sel, angka 1, 2, 3 adalah urutan kategori.'),
  catat(['TP kategori k = sel diagonal, FN = sisa baris k, FP = sisa kolom k, TN = semua sel di luar baris dan kolom k.','Model ordinal benar menebak 35 Lambat, 40 Normal, dan 36 Cepat dari 200 pengiriman.']),
  jebak(['Baris = aktual, kolom = prediksi. Kalau soal memberi tabel terbalik, FN dan FP ikut tertukar.','TN multiclass terdiri atas beberapa sel. TN Lambat = 40 + 15 + 23 + 36 = 114.'])]})

def mrow(p): return [p['kelas'],a(p['rec']),a(p['spe']),a(p['pre']),a(p['f1']),a(p['bal'])]
B3.append({'id':'ev-2','judul':'Metrik per kategori','meta':'Recall, specificity, precision, F1',
 'kenapa':"<p>Setelah tiap kategori punya tabel 2×2 sendiri, rumus evaluasi biner tinggal dipakai ulang. <span class=\"mark\">Yang membedakan hanya penyebutnya, recall dibagi aktual, precision dibagi prediksi, specificity dibagi aktual negatif</span>.</p>",
 'blok':[soal_kirim([6]),
  bawa('confusion matrix',['Kategori','TP','FN','FP','TN'],[[p['kelas'],p['TP'],p['FN'],p['FP'],p['TN']] for p in per],dari=True),
  rumus(r"\begin{aligned}\text{Recall}_k&=\frac{TP_k}{TP_k+FN_k}, & \text{Spec}_k&=\frac{TN_k}{TN_k+FP_k}\\ \text{Prec}_k&=\frac{TP_k}{TP_k+FP_k}, & F1_k&=\frac{2TP_k}{2TP_k+FP_k+FN_k}\end{aligned}",judul='Rumus per kategori'),
  rumus(r"\begin{aligned}\text{Recall}_{\text{Lambat}}&=\frac{35}{35+27}=%s & \text{Spec}_{\text{Lambat}}&=\frac{114}{114+24}=%s\\ \text{Prec}_{\text{Lambat}}&=\frac{35}{35+24}=%s & F1_{\text{Lambat}}&=\frac{2(35)}{2(35)+24+27}=%s\end{aligned}"%(a(per[0]['rec']),a(per[0]['spe']),a(per[0]['pre']),a(per[0]['f1'])),judul='Contoh Lambat'),
  tab(['Kategori','Recall','Specificity','Precision','F1','Balanced'],[mrow(p) for p in per],judul='Metrik per kategori',sorot=[1]),
  sheet(['P','Q','R','S','T','U','V','W','X','Y'],[
    ['10']+[C(h,b=1) for h in ['Kategori','n aktual','TP','FN','FP','TN','Recall','Specificity','Precision','F1']],
    ['11',C('Lambat',b=1),C('62',f='=T4',k='Total baris Lambat di confusion matrix.'),C('35',f='=Q4',k='Diagonal Lambat.'),C('27',f='=Q11-R11',k='n aktual − TP.'),C('24',f='=Q7-R11',k='Total kolom Lambat − TP.'),C('114',f='=$C$10-R11-S11-T11',k='n − TP − FN − FP.'),
     C(xl(per[0]['rec']),f='=R11/(R11+S11)'),C(xl(per[0]['spe']),f='=U11/(U11+T11)'),C(xl(per[0]['pre']),f='=IF(R11+T11=0,0,R11/(R11+T11))',k='IF mencegah pembagian nol kalau kategori tidak pernah diprediksi.'),C(xl(per[0]['f1']),f='=IF(R11=0,0,2*R11/(2*R11+T11+S11))')]],judul='Sheet Evaluasi, metrik per kategori (baris Lambat)',cat='Baris Normal dan Cepat memakai rumus yang sama, hanya TP-nya diagonal lain (R5 dan S6).'),
  catat([f"Kategori Cepat paling baik dikenali (F1 {a(per[2]['f1'])}), Normal paling sulit (F1 {a(per[1]['f1'])}, precision {a(per[1]['pre'])}).",f"Specificity Normal hanya {a(per[1]['spe'])} karena banyak Lambat dan Cepat yang ditebak Normal."]),
  jebak(['Kategori tengah di model ordinal biasanya paling sulit ditebak karena peluangnya jarang menjadi yang terbesar.']),
  lat([{'q':'Hitung precision kategori Cepat.','k':round(per[2]['pre'],3),'tol':0.001,'jw':f"TP 36, FP 2 + 15 = 17, precision = 36/53 = {a(per[2]['pre'])}."},{'q':'Hitung recall kategori Normal.','k':round(per[1]['rec'],3),'tol':0.001,'jw':f"40/75 = {a(per[1]['rec'])}."}])]})

B3.append({'id':'ev-3','judul':'Rata-rata macro, weighted, micro, dan baseline','meta':'Satu angka untuk seluruh model',
 'kenapa':"<p>Tiga nilai per kategori perlu diringkas jadi satu angka. <span class=\"mark\">Macro memberi bobot sama ke semua kategori, weighted memberi bobot sesuai banyak data aktual, micro menggabungkan TP, FP, FN dulu</span>. Pada data timpang, macro yang paling tepat menunjukkan kategori kecil yang gagal ditebak.</p>",
 'blok':[soal_kirim([6]),
  rumus(r"\bar M_{\text{macro}}=\frac1K\sum_k M_k,\qquad \bar M_{w}=\frac1N\sum_k n_kM_k,\qquad \text{Micro }F1=\frac{\sum TP}{\sum TP+\sum FP}=\text{Accuracy}",judul='Rumus agregasi'),
  rumus(r"\begin{aligned}\text{Macro }F1&=\frac{%s+%s+%s}{3}=%s\\ \text{Weighted }F1&=\frac{62(%s)+75(%s)+63(%s)}{200}=%s\\ \text{Accuracy}&=\frac{35+40+36}{200}=%s\end{aligned}"%(a(per[0]['f1']),a(per[1]['f1']),a(per[2]['f1']),a(ag['macro_f1']),a(per[0]['f1']),a(per[1]['f1']),a(per[2]['f1']),a(ag['w_f1']),a(ag['acc'])),judul='Contoh hitung'),
  tab(['Ukuran','Recall','Specificity','Precision','F1'],[['Macro',a(ag['macro_rec']),a(ag['macro_spe']),a(ag['macro_pre']),a(ag['macro_f1'])],['Weighted',a(ag['w_rec']),a(ag['w_spe']),a(ag['w_pre']),a(ag['w_f1'])]],judul='Rata-rata'),
  tab(['Ukuran','Nilai','Artinya'],[['Accuracy = micro F1',a(ag['acc']),'55,5% pengiriman ditebak benar'],['Error rate',a(ag['err']),'1 − accuracy'],['Baseline (tebak Normal semua)',a(ag['base']),'Model naik 18 poin % dari baseline'],
   ['Log loss',a(ag['logloss']),'Rata-rata −ln(peluang kategori aktual), makin kecil makin baik'],['Log loss baseline',a(ag['logloss_base']),'Model dengan peluang = proporsi kelas']],kiri=[2],judul='Ringkasan model'),
  rumus(r"\text{Log loss}=-\frac1N\sum_{i=1}^{N}\sum_{k=1}^{K}y_{ik}\ln p_{ik}=-\frac1N\sum_i\ln p_{i,\text{aktual}}",judul='Log loss'),
  kartu('Accuracy paradox',"<p class='j'>Kalau 98% data berada di satu kategori, model yang selalu menebak kategori itu sudah akurat 98% walau tidak pernah mengenali kategori lain. Karena itu accuracy selalu dibandingkan dengan baseline, dan macro recall atau macro F1 ikut dilaporkan. Di data pengiriman kategori relatif seimbang, jadi accuracy dan macro tidak berbeda jauh.</p>"),
  catat([f"Accuracy {a(ag['acc'])} (micro F1 sama), di atas baseline {a(ag['base'])}. Macro F1 {a(ag['macro_f1'])}, weighted F1 {a(ag['w_f1'])}.",f"Log loss {a(ag['logloss'])} lebih kecil dari baseline {a(ag['logloss_base'])}, jadi peluang yang diberikan model lebih informatif daripada proporsi kelas."]),
  jebak(['Macro F1 = rata-rata F1 per kategori, bukan F1 dari macro precision dan macro recall.','Micro precision = micro recall = micro F1 = accuracy untuk klasifikasi satu label.'])]})
