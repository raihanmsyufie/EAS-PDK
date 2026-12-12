def thrrows(k):
    return [[a(r['t'],1),r['TP'],r['FN'],r['FP'],r['TN'],a(r['tpr']),a(r['fpr']),a(r['pre']),a(r['f1']),a(r['J'])] for r in thr[k]['rows']]
THH=['Threshold','TP','FN','FP','TN','TPR','FPR','Precision','F1','Youden J']
# breakdown FP lambat 0.5
yv=[int(r[0]) for r in D]
br=[[sum(1 for i in range(200) if yv[i]==c and (P[i][0]>0.5)==s) for s in (True,False)] for c in (1,2,3)]
B3.append({'id':'ev-4','judul':'Threshold one-vs-rest, cara SPSS','meta':'Compute Variable lalu Crosstabs',
 'kenapa':"<p>Prediksi PRE_1 memakai aturan peluang terbesar. Soal threshold memakai aturan lain, yaitu satu kategori dianggap positif kalau peluangnya melewati batas tertentu. <span class=\"mark\">Tiap kategori dan tiap threshold menghasilkan satu tabel 2×2 sendiri</span>. Langkah ini menunjukkan cara SPSS untuk satu threshold, supaya terlihat kenapa Excel lebih cepat untuk banyak threshold.</p>",
 'blok':[soal_kirim([7]),
  dialog('Compute Variable','Transform > Compute Variable',[{'l':'Target Variable','v':'lambat_05','a':'Nama variabel baru, satu variabel untuk satu kategori dan satu threshold.'},{'l':'Numeric Expression','v':'EST1_1 > 0.5','a':'Ekspresi logika menghasilkan 1 kalau benar dan 0 kalau salah. 1 berarti diprediksi Lambat, 0 berarti diprediksi Normal atau Cepat.'}]),
  dialog('Crosstabs','Analyze > Descriptive Statistics > Crosstabs',[{'l':'Row(s)','daftar':['Y']},{'l':'Column(s)','daftar':['lambat_05'],'a':'Kolom 1 = diprediksi Lambat, kolom 0 = diprediksi bukan Lambat.'}]),
  tab(['Y \\ lambat_05','1 (Lambat)','0 (bukan Lambat)','Total'],[['Lambat',br[0][0],br[0][1],62],['Normal',br[1][0],br[1][1],75],['Cepat',br[2][0],br[2][1],63]],judul='Hasil Crosstabs, threshold 0,5 untuk Lambat'),
  rumus(r"\begin{aligned}TP&=%d,\quad FN=%d\\ FP&=%d+%d=%d,\quad TN=%d+%d=%d\\ TPR&=\frac{%d}{62}=%s,\qquad FPR=\frac{%d}{138}=%s\end{aligned}"%(br[0][0],br[0][1],br[1][0],br[2][0],br[1][0]+br[2][0],br[1][1],br[2][1],br[1][1]+br[2][1],br[0][0],a(br[0][0]/62),br[1][0]+br[2][0],a((br[1][0]+br[2][0])/138)),judul='Dibaca jadi tabel 2×2'),
  kartu('Kenapa pindah ke Excel',"<p class='j'>Threshold 0,1 sampai 0,9 untuk tiga kategori berarti 27 variabel Compute dan 27 tabel Crosstabs, lalu semua angkanya disalin manual. Di Excel, cukup tempel EST sekali dan satu rumus COUNTIFS ditarik ke seluruh tabel. Cara SPSS tetap berguna untuk mengecek satu titik.</p>"),
  catat([f"Threshold 0,5 kategori Lambat, TP {br[0][0]}, FN {br[0][1]}, FP {br[1][0]+br[2][0]}, TN {br[1][1]+br[2][1]}, sehingga TPR {a(br[0][0]/62)} dan FPR {a((br[1][0]+br[2][0])/138)}."]),
  jebak(['Pakai tanda &gt; seperti file latihan kelas. Kalau soal menulis ≥, ganti ekspresinya menjadi EST1_1 &gt;= 0.5.','EST1_1 untuk kategori kode terkecil, EST2_1 kategori kedua, EST3_1 kategori ketiga. Jangan tertukar saat ganti kategori.'])]})

k1rows=thr[0]['rows']
def thsheet():
    rows=[['36',C('Kategori ke-',tx=1),C('1',hl=1),C('n positif',tx=1),C('62',f='=Q11',k='n aktual Lambat dari tabel metrik.'),C('n negatif',tx=1),C('138',f='=$C$10-S36',k='n − n positif.')],
          ['37']+[C(h,b=1) for h in ['Threshold','TP','FN','FP','TN','TPR','FPR']],
          ['38',C('titik (0,0)',tx=1),'0',C('62',f='=$S$36'),'0',C('138',f='=$U$36'),C('0.000',f='=Q38/(Q38+R38)'),C('0.000',f='=S38/(S38+T38)')]]
    for i,r_ in enumerate(sorted(k1rows,key=lambda r:-r['t'])[:3]):
        e=39+i
        rows.append([str(e),C(f"{r_['t']:.1f}",hl=1),C(str(r_['TP']),f=f'=COUNTIFS($F$14:$F$2013,$Q$36,INDEX($C$14:$E$2013,0,$Q$36),">"&P{e})',k='Hitung baris dengan Y ke- = kategori positif DAN peluang kategori itu > threshold. INDEX(EST,0,k) mengambil kolom EST ke-k.'),
            C(str(r_['FN']),f=f'=$S$36-Q{e}',k='Positif yang tidak lolos threshold.'),C(str(r_['FP']),f=f'=COUNTIFS(INDEX($C$14:$E$2013,0,$Q$36),">"&P{e})-Q{e}',k='Semua yang lolos threshold dikurangi TP.'),
            C(str(r_['TN']),f=f'=$U$36-S{e}',k='Negatif yang tidak lolos.'),C(xl(r_['tpr']),f=f'=Q{e}/(Q{e}+R{e})'),C(xl(r_['fpr']),f=f'=S{e}/(S{e}+T{e})')])
    rows.append(['gap'])
    return rows
B3.append({'id':'ev-5','judul':'Threshold 0,1 sampai 0,9 di Excel dari nol','meta':'Satu rumus COUNTIFS untuk 27 tabel',
 'kenapa':"<p>Hitungan threshold sebenarnya hanya menghitung baris. TP adalah banyak baris yang kategori aktualnya positif dan peluangnya lebih dari threshold. <span class=\"mark\">COUNTIFS dengan dua syarat menghitung TP, COUNTIFS dengan satu syarat menghitung semua yang lolos, lalu FN, FP, TN tinggal dikurangkan</span>.</p>",
 'blok':[soal_kirim([7]),
  bawa('data Excel',['Kolom','Isi'],[['F14:F2013','Y ke- (1 Lambat, 2 Normal, 3 Cepat)'],['C14:E2013',mark('EST1, EST2, EST3')],['Q11:Q13','n aktual tiap kategori']],dari=True),
  rumus(r"\begin{aligned}TP(t)&=\#\{i: Y_i=k,\ p_{ik}>t\}\\ FP(t)&=\#\{i: p_{ik}>t\}-TP(t)\\ FN(t)&=n_k-TP(t),\qquad TN(t)=(n-n_k)-FP(t)\\ TPR&=\frac{TP}{TP+FN},\qquad FPR=\frac{FP}{FP+TN}\end{aligned}",judul='Logika satu baris threshold'),
  sheet(['P','Q','R','S','T','U','V'],thsheet(),judul='Sheet Evaluasi, blok threshold kategori Lambat',cat='Threshold ditulis turun dari 0,9 ke 0,1 supaya FPR naik berurutan, siap untuk kurva ROC. Q39 sampai V39 diisi sekali lalu ditarik ke bawah. Blok Normal dan Cepat adalah salinan blok ini dengan Q36 diganti 2 dan 3.'),
  tab(THH,thrrows(0),judul='Lambat sebagai positif',sorot=[4]),
  tab(THH,thrrows(1),judul='Normal sebagai positif',sorot=[4]),
  tab(THH,thrrows(2),judul='Cepat sebagai positif',sorot=[4]),
  catat(['Threshold turun, TP dan FP sama-sama naik, jadi TPR naik sekaligus FPR naik.','Normal tidak pernah lolos threshold 0,5 ke atas karena peluang Normal paling tinggi 0,49 di data ini.']),
  jebak(['Kalau pakai SUMPRODUCT, bentuknya <code>=SUMPRODUCT(($F$14:$F$213=1)*($C$14:$C$213>P39))</code>. Hasilnya sama, tetapi rentang harus pas dengan data, tidak boleh berisi baris kosong.','Threshold di sel P39 dirujuk dengan ">"&amp;P39, bukan ">P39".']),
  lat([{'q':'Pada threshold 0,3 kategori Cepat, berapa FPR?','k':round([r for r in thr[2]['rows'] if r['t']==0.3][0]['fpr'],3),'tol':0.001,'jw':f"FP {[r for r in thr[2]['rows'] if r['t']==0.3][0]['FP']} dari 137 negatif, FPR = {a([r for r in thr[2]['rows'] if r['t']==0.3][0]['fpr'])}."}])]})

def pts(k):
    p=[(0,0)]+[(r['fpr'],r['tpr']) for r in sorted(thr[k]['rows'],key=lambda r:-r['t'])]+[(1,1)]
    return [[round(x,4),round(y,4)] for x,y in p]
mac=[]
for i,t in enumerate([0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0.1]):
    rr=[[r for r in thr[k]['rows'] if r['t']==t][0] for k in range(3)]
    mac.append((t,sum(r['tpr'] for r in rr)/3,sum(r['fpr'] for r in rr)/3))
macpts=[[0,0]]+[[round(m[2],4),round(m[1],4)] for m in mac]+[[1,1]]
aucmac=sum((macpts[i][0]-macpts[i-1][0])*(macpts[i][1]+macpts[i-1][1])/2 for i in range(1,len(macpts)))
trap_l=[]; pl_=pts(0)
LBL=['(0,0)']+[a(t,1) for t in [0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0.1]]+['(1,1)']
for i in range(1,len(pl_)): trap_l.append([LBL[i], a(pl_[i][0]), a(pl_[i][1]), a(pl_[i][0]-pl_[i-1][0]), a((pl_[i][1]+pl_[i-1][1])/2), a((pl_[i][0]-pl_[i-1][0])*(pl_[i][1]+pl_[i-1][1])/2,4)])
B3.append({'id':'ev-6','judul':'Kurva ROC dan AUC','meta':'Trapesium dari threshold, AUC lengkap dari SPSS',
 'kenapa':"<p>Satu threshold memberi satu titik (FPR, TPR). Sembilan threshold ditambah titik (0,0) dan (1,1) membentuk kurva ROC. <span class=\"mark\">Luas di bawah kurva (AUC) adalah peluang model memberi skor lebih tinggi ke observasi positif daripada ke observasi negatif</span>.</p>",
 'blok':[soal_kirim([7]),
  {'t':'roc','judul':'Kurva ROC per kategori dari threshold 0,1 sampai 0,9','seri':[{'nama':f"Lambat (AUC {a(thr[0]['auc_tr'])})",'titik':pts(0)},{'nama':f"Normal (AUC {a(thr[1]['auc_tr'])})",'titik':pts(1)},{'nama':f"Cepat (AUC {a(thr[2]['auc_tr'])})",'titik':pts(2)},{'nama':f"Macro (AUC {a(aucmac)})",'titik':macpts,'warna':'var(--ink)','putus':True}],
   'cat':'Garis putus abu-abu adalah model acak (AUC 0,5). Kurva macro adalah rata-rata TPR dan FPR tiga kategori di tiap threshold.'},
  rumus(r"AUC=\sum_{i}(FPR_i-FPR_{i-1})\times\frac{TPR_i+TPR_{i-1}}{2}",judul='AUC trapesium'),
  tab(['Titik','FPR','TPR','ΔFPR','Rata-rata TPR','Luas'],trap_l,judul='Tabel trapesium kategori Lambat'),
  rumus(r"AUC_{\text{Lambat}}=\sum\text{Luas}=%s"%a(thr[0]['auc_tr']),judul='Hasil'),
  dialog('ROC Curve','Analyze > Classify > ROC Curve',[{'l':'Test Variable','daftar':['EST1_1'],'a':'Skor kategori yang dijadikan positif.'},{'l':'State Variable','v':'Y','a':'Kategori aktual.'},{'l':'Value of State Variable','v':'1','a':'Kode kategori positif (Lambat = 1). Ulangi dengan EST2_1 dan nilai 2, lalu EST3_1 dan nilai 3.'},
   {'seksi':'Display'},{'cek':True,'l':'ROC Curve'},{'cek':True,'l':'With diagonal reference line'},{'cek':True,'l':'Standard error and confidence interval'}]),
  tab(['Kategori','AUC trapesium (9 threshold)','AUC lengkap (SPSS ROC Curve)','Kategori AUC'],[[t['kelas'],a(t['auc_tr']),a(t['auc']),'Baik' if t['auc']>=0.8 else 'Cukup' if t['auc']>=0.7 else 'Lemah'] for t in thr]+[['Macro',a(aucmac),a(sum(t['auc'] for t in thr)/3),'Cukup']],judul='Perbandingan AUC'),
  rumus(r"AUC=\frac{R_1-n_1(n_1+1)/2}{n_1\,n_0}=\frac{8755-62(63)/2}{62\times138}=%s"%a(thr[0]['auc']),[['R_1','jumlah peringkat skor observasi positif (diurutkan kecil ke besar)'],['n_1, n_0','banyak positif dan negatif']],'AUC lengkap di Excel, metode peringkat'),
  kartu('Di template',ul(['Kolom L sampai N sheet Evaluasi berisi <code>=RANK.AVG(C14,C$14:C$2013,1)</code>, peringkat tiap skor.','R1 = <code>=SUMIFS(L14:L2013,F14:F2013,1)</code>, lalu AUC dengan rumus di atas. Hasilnya sama persis dengan SPSS.','AUC trapesium dari 9 threshold sedikit lebih kecil dari AUC lengkap karena kurvanya kasar.'])),
  tab(['AUC','Kategori'],[['0,9 sampai 1','Sangat baik'],['0,8 sampai 0,9','Baik'],['0,7 sampai 0,8','Cukup'],['0,6 sampai 0,7','Lemah'],['0,5','Acak']]),
  catat([f"AUC Lambat {a(thr[0]['auc'])} (cukup), Normal {a(thr[1]['auc'])} (lemah), Cepat {a(thr[2]['auc'])} (baik). Model paling mampu membedakan pengiriman Cepat dari yang lain.",f"Dari 9 threshold, AUC trapesium Lambat {a(thr[0]['auc_tr'])}, Normal {a(thr[1]['auc_tr'])}, Cepat {a(thr[2]['auc_tr'])}, macro {a(aucmac)}."]),
  jebak(['Urutkan titik menurut FPR naik dan tambahkan (0,0) serta (1,1). Lupa titik ujung membuat AUC kekecilan.','Value of State Variable harus kode kategori positif. Salah isi membuat AUC menjadi 1 − AUC.']),
  lat([{'q':'Kalau ROC hanya punya satu titik (FPR 0,2; TPR 0,7) selain ujung, berapa AUC trapesiumnya?','k':0.75,'tol':0.001,'jw':'(1 + 0,7 − 0,2)/2 = 0,75.'}])]})

def best(k,key):
    r=max(thr[k]['rows'],key=lambda r:r[key]); return r
B3.append({'id':'ev-7','judul':'Memilih threshold','meta':'Youden J, F1, biaya kesalahan',
 'kenapa':"<p>Threshold terbaik bergantung pada kesalahan mana yang lebih mahal. <span class=\"mark\">Youden J mencari titik yang paling jauh di atas garis acak, F1 mencari keseimbangan precision dan recall</span>.</p>",
 'blok':[soal_kirim([7]),
  rumus(r"J=TPR-FPR=\text{Sensitivity}+\text{Specificity}-1",judul='Youden J'),
  tab(['Kategori','Threshold J maks','J','TPR','FPR','Threshold F1 maks','F1'],[[t['kelas'],a(best(k,'J')['t'],1),a(best(k,'J')['J']),a(best(k,'J')['tpr']),a(best(k,'J')['fpr']),a(best(k,'f1')['t'],1),a(best(k,'f1')['f1'])] for k,t in enumerate(thr)],judul='Threshold terbaik tiap kategori'),
  kartu('Arah pergeseran threshold',ul(['Threshold turun, lebih banyak yang dianggap positif, recall naik, FP naik, precision cenderung turun.','Threshold naik, lebih sedikit yang dianggap positif, precision cenderung naik, FN naik.','Kalau melewatkan pengiriman Lambat mahal (pelanggan kecewa), pilih threshold Lambat rendah supaya recall tinggi.'])),
  catat([f"Untuk kategori Lambat, J maksimum {a(best(0,'J')['J'])} di threshold {a(best(0,'J')['t'],1)} dengan TPR {a(best(0,'J')['tpr'])} dan FPR {a(best(0,'J')['fpr'])}."])]})

# ---- moda evaluasi
CMm=EVm['CM']; pm=EVm['per']; am=EVm['agg']; tm=EVm['thr']
def ptsm(k):
    p=[(0,0)]+[(r['fpr'],r['tpr']) for r in sorted(tm[k]['rows'],key=lambda r:-r['t'])]+[(1,1)]
    return [[round(x,4),round(y,4)] for x,y in p]
B3.append({'id':'ev-8','judul':'Evaluasi model multinomial moda','meta':'Template yang sama, data berbeda',
 'kenapa':"<p>Cara evaluasi tidak bergantung pada jenis model. <span class=\"mark\">Begitu EST tersedia, langkah 3.1 sampai 3.7 berlaku sama untuk multinomial</span>. Yang diganti hanya kode kategori (0, 1, 2) dan nama kategori di C4:C9 template.</p>",
 'blok':[soal_moda([7]),
  bawa('model moda',['Kolom','Isi'],[['Y_Moda','kode 0 Kereta, 1 Kapal, 2 Truk'],['EST1_1, EST2_1, EST3_1',mark('peluang Kereta, Kapal, Truk')]],dari=True),
  tab(['Aktual \\ Prediksi','Kereta','Kapal','Truk','Total'],cmrows(CMm,mY),judul='Confusion matrix model moda'),
  tab(['Kategori','TP','FN','FP','TN','Recall','Specificity','Precision','F1'],[[p['kelas'],p['TP'],p['FN'],p['FP'],p['TN'],a(p['rec']),a(p['spe']),a(p['pre']),a(p['f1'])] for p in pm]+[['Macro','','','','',a(am['macro_rec']),a(am['macro_spe']),a(am['macro_pre']),a(am['macro_f1'])],['Weighted','','','','',a(am['w_rec']),a(am['w_spe']),a(am['w_pre']),a(am['w_f1'])]],judul='Metrik'),
  tab(['Ukuran','Nilai'],[['Accuracy',a(am['acc'])],['Baseline (Kapal)',a(am['base'])],['Log loss',a(am['logloss'])],['Log loss baseline',a(am['logloss_base'])]],judul='Ringkasan'),
  {'t':'roc','judul':'Kurva ROC model moda (threshold 0,1 sampai 0,9)','seri':[{'nama':f"Kereta (AUC {a(tm[0]['auc_tr'])})",'titik':ptsm(0)},{'nama':f"Kapal (AUC {a(tm[1]['auc_tr'])})",'titik':ptsm(1)},{'nama':f"Truk (AUC {a(tm[2]['auc_tr'])})",'titik':ptsm(2)}]},
  tab(['Kategori','AUC trapesium','AUC lengkap'],[[t['kelas'],a(t['auc_tr']),a(t['auc'])] for t in tm],judul='AUC'),
  tab(THH,[[a(r['t'],1),r['TP'],r['FN'],r['FP'],r['TN'],a(r['tpr']),a(r['fpr']),a(r['pre']),a(r['f1']),a(r['J'])] for r in tm[0]['rows']],judul='Threshold, Kereta sebagai positif'),
  tab(THH,[[a(r['t'],1),r['TP'],r['FN'],r['FP'],r['TN'],a(r['tpr']),a(r['fpr']),a(r['pre']),a(r['f1']),a(r['J'])] for r in tm[1]['rows']],judul='Threshold, Kapal sebagai positif'),
  tab(THH,[[a(r['t'],1),r['TP'],r['FN'],r['FP'],r['TN'],a(r['tpr']),a(r['fpr']),a(r['pre']),a(r['f1']),a(r['J'])] for r in tm[2]['rows']],judul='Threshold, Truk sebagai positif'),
  catat([f"Accuracy {a(am['acc'])}, di atas baseline {a(am['base'])}. Macro F1 {a(am['macro_f1'])}, weighted F1 {a(am['w_f1'])}.",f"Kapal paling mudah dikenali (recall {a(pm[1]['rec'])}), Kereta paling sering tertukar dengan Kapal (59 pengiriman).",f"AUC lengkap Kereta {a(tm[0]['auc'])}, Kapal {a(tm[1]['auc'])}, Truk {a(tm[2]['auc'])}."])]})

B3.append({'id':'ev-9','judul':'Template sekali tempel','meta':'Urutan kerja evaluasi saat ujian',
 'kenapa':"<p>Saat ujian waktunya terbatas. <span class=\"mark\">Template menyimpan semua rumus langkah 3.1 sampai 3.6, jadi pekerjaan tinggal menempel empat kolom dari SPSS</span> lalu menyalin angka ke lembar jawaban.</p>",
 'blok':[{'t':'unduh','judul':'Template EAS PDK','html':"<p class='j'>Sheet Evaluasi sudah berisi contoh data pengiriman. Angka di dalamnya sama dengan halaman ini, jadi bisa dipakai mengecek apakah template berjalan di laptop.</p>",'href':'Template%20EAS%20PDK.xlsx','label':'Unduh Template EAS PDK.xlsx','nama':'Template EAS PDK.xlsx'},
  kartu('Urutan kerja',ol(['Jalankan NOMREG atau PLUM dengan Save peluang dan kategori prediksi.','Data View, blok Y lalu Ctrl + blok EST1_1, EST2_1, EST3_1, salin.','Template sheet Evaluasi, hapus B14:E2013, klik B14, tempel.','Isi kode kategori C4:C6 dan nama C7:C9.','Salin hasil, confusion matrix di P2, metrik di P9, ringkasan di P17, AUC lengkap di P28, blok threshold mulai P35, blok macro di P80, grafik ROC di AC35.','Kalau threshold soal berbeda dari 0,1 sampai 0,9, ganti angka di kolom threshold (sel kuning), semua kolom lain ikut berubah.'])),
  tab(['Sel','Isi'],[['P2:T7','Confusion matrix'],['P9:Z15','Metrik per kategori, macro, weighted'],['P17:Q26','Accuracy, error, micro F1, baseline, log loss'],['P28:U32','AUC lengkap per kategori'],['P35:AA76','Tiga blok threshold, AUC trapesium di W36, W51, W66'],['P80:X93','Blok macro, AUC macro di Q81'],['AC35','Grafik ROC']],kiri=[1],judul='Peta sel sheet Evaluasi'),
  jebak(['Kolom EST yang ditempel harus urut kategori kode terkecil sampai terbesar, sama dengan urutan C4:C6.','Kalau data lebih dari 2000 baris, tarik rumus F sampai N ke bawah dan perluas rentang COUNTIFS.'])]})
