# ================= BABAK 6 CHEAT SHEET, 7 KILAT =================
from scipy import stats as st
B6=[]
B6.append({'id':'cs-model','judul':'Cheat sheet 1 · rumus model','meta':'Wajib = pasti dipakai di soal hitung, Esensial = penting untuk teori atau jarang keluar',
 'kenapa':"<p>Tanda <span class=\"flag w\">Wajib</span> berarti rumus ini hampir pasti dipakai untuk menghitung jawaban. Tanda <span class=\"flag e\">Esensial</span> berarti rumus ini menjelaskan konsep atau dipakai di soal tertentu. <span class=\"mark\">Kalau ruang kertas sempit, tulis yang Wajib dulu</span>.</p>",
 'blok':[
  rumus(r"\ln\frac{P(Y=j)}{P(Y=K)}=g_j=\beta_{j0}+\beta_{j1}X_1+\cdots+\beta_{jp}X_p",judul='Multinomial, logit kategori j vs referensi K '+flag(1)),
  rumus(r"P(Y=j)=\frac{e^{g_j}}{1+\sum_{m=1}^{K-1}e^{g_m}},\qquad P(Y=K)=\frac{1}{1+\sum_{m=1}^{K-1}e^{g_m}}",judul='Multinomial, peluang '+flag(1)),
  rumus(r"\text{logit}\,P(Y\le j)=\theta_j-(\beta_1X_1+\cdots+\beta_pX_p),\qquad P(Y\le j)=\frac{1}{1+e^{-(\theta_j-\eta)}}",judul='Ordinal, logit kumulatif versi SPSS '+flag(1)),
  rumus(r"P(Y=1)=P(Y\le1),\quad P(Y=j)=P(Y\le j)-P(Y\le j-1),\quad P(Y=J)=1-P(Y\le J-1)",judul='Ordinal, peluang tiap kategori '+flag(1)),
  rumus(r"OR=e^{\beta},\qquad OR_{c}=e^{c\beta},\qquad OR_{\text{dibalik}}=\frac{1}{e^{\beta}}=e^{-\beta}",judul='Odds ratio '+flag(1)),
  rumus(r"g(x)=\ln\frac{\pi}{1-\pi}=\beta_0+\sum\beta_kX_k,\qquad \pi=\frac{e^{g}}{1+e^{g}}",judul='Biner '+flag(0)),
  tab(['Model','Banyak parameter slope','df uji serentak'],[['Biner','p (dummy dihitung satu-satu)','p'],['Multinomial','(K − 1) × p','(K − 1) × p'],['Ordinal','p','p'],['Satu prediktor kategorik c kategori, multinomial','(K − 1)(c − 1)','df uji LR prediktor itu']],judul='Hitung df '+flag(1)),
  tab(['Tanda B','Multinomial','Ordinal (SPSS)'],[['B > 0, OR > 1','Odds kategori j naik dibanding referensi','Cenderung ke kategori lebih tinggi'],['B < 0, OR < 1','Odds kategori j turun dibanding referensi','Cenderung ke kategori lebih rendah']],kiri=[1,2],judul='Membaca arah '+flag(1))]})
crit=[[str(d),a(st.chi2.ppf(.95,d))] for d in range(1,16)]
B6.append({'id':'cs-uji','judul':'Cheat sheet 2 · rumus uji dan nilai kritis','meta':'Uji serentak, parsial, kesesuaian, garis sejajar',
 'blok':[
  rumus(r"G=(-2\ln L_0)-(-2\ln L_p)\sim\chi^2_{(df)},\quad \text{tolak }H_0\text{ jika }G>\chi^2_{(\alpha;df)}",judul='Uji serentak '+flag(1)),
  rumus(r"W=\left(\frac{\hat\beta}{SE}\right)^2\sim\chi^2_{(1)},\quad \text{tolak }H_0\text{ jika }W>3{,}841",judul='Uji Wald '+flag(1)),
  rumus(r"G_X=(-2\ln L_{\text{tanpa }X})-(-2\ln L_{\text{penuh}})\sim\chi^2_{((K-1)(c-1))}",judul='Uji likelihood ratio per prediktor (multinomial) '+flag(1)),
  rumus(r"\chi^2_{PL}=(-2\ln L_{\text{ordinal}})-(-2\ln L_{\text{umum}}),\quad df=(J-2)\,p,\quad \text{gagal tolak }H_0\Rightarrow\text{asumsi terpenuhi}",judul='Uji garis sejajar (ordinal) '+flag(1)),
  rumus(r"\chi^2_P=\sum\frac{(O-E)^2}{E},\qquad D=2\sum O\ln\frac{O}{E},\quad \text{Sig.}>\alpha\Rightarrow\text{model sesuai}",judul='Pearson dan Deviance '+flag(0)),
  rumus(r"R^2_{CS}=1-e^{-G/n},\quad R^2_N=\frac{R^2_{CS}}{1-e^{2\ln L_0/n}},\quad R^2_{McF}=1-\frac{\ln L_p}{\ln L_0}",judul='Pseudo R² '+flag(0)),
  rumus(r"\chi^2=\sum\frac{(O_{ij}-E_{ij})^2}{E_{ij}},\quad E_{ij}=\frac{n_{i\cdot}n_{\cdot j}}{n},\quad df=(b-1)(k-1),\quad V=\sqrt{\frac{\chi^2}{n(\min(b,k)-1)}}",judul='Uji independensi dan Cramer V '+flag(0)),
  tab(['df','χ²(0,05; df)'],crit,judul='Nilai kritis χ² α = 0,05, di Excel =CHISQ.INV.RT(0.05,df) '+flag(1)),
  tab(['Uji','Yang diharapkan','Keputusan kalau Sig. < 0,05'],[['Independensi','Tolak H0 (ada hubungan)','Ada hubungan'],['Serentak','Tolak H0','Model signifikan'],['Parsial Wald / LR','Tolak H0','Prediktor signifikan'],['Kesesuaian Pearson / Deviance','Gagal tolak H0','Model tidak sesuai'],['Garis sejajar','Gagal tolak H0','Asumsi dilanggar']],kiri=[1,2],judul='Arah keputusan '+flag(1))]})
B6.append({'id':'cs-eval','judul':'Cheat sheet 3 · rumus evaluasi','meta':'Confusion matrix, metrik, threshold, ROC, AUC',
 'blok':[
  tab(['Kategori k','Cara ambil dari tabel 3×3'],[['TP','sel diagonal k'],['FN','jumlah baris k − TP'],['FP','jumlah kolom k − TP'],['TN','n − TP − FN − FP']],kiri=[1],judul='One-vs-rest '+flag(1)),
  rumus(r"\begin{aligned}\text{Acc}&=\frac{\sum n_{kk}}{N}, & \text{Rec}&=\frac{TP}{TP+FN}, & \text{Spec}&=\frac{TN}{TN+FP}\\ \text{Prec}&=\frac{TP}{TP+FP}, & F1&=\frac{2TP}{2TP+FP+FN} & &\end{aligned}",judul='Metrik per kategori '+flag(1)),
  rumus(r"\bar M_{\text{macro}}=\frac1K\sum_k M_k,\qquad \bar M_w=\frac1N\sum_k n_kM_k",judul='Macro dan weighted '+flag(1)),
  rumus(r"\text{Micro }F1=\frac{\sum TP}{\sum TP+\sum FP}=\text{Accuracy},\qquad \text{Error}=1-\text{Acc},\qquad \text{Balanced}=\frac{\text{Rec}+\text{Spec}}{2}",judul='Micro, error, balanced '+flag(0)),
  rumus(r"TPR=\frac{TP}{TP+FN},\quad FPR=\frac{FP}{FP+TN}=1-\text{Spec},\quad \text{positif jika }p_k>t",judul='Titik ROC per threshold '+flag(1)),
  rumus(r"AUC=\sum_i(FPR_i-FPR_{i-1})\,\frac{TPR_i+TPR_{i-1}}{2},\quad \text{urut FPR naik, tambah }(0,0)\text{ dan }(1,1)",judul='AUC trapesium '+flag(1)),
  rumus(r"AUC=\frac{R_1-n_1(n_1+1)/2}{n_1n_0},\qquad AUC_{\text{satu titik}}=\frac{1+TPR-FPR}{2}",judul='AUC peringkat dan satu titik '+flag(0)),
  rumus(r"\text{Log loss}=-\frac1N\sum_i\ln p_{i,\text{aktual}},\qquad J=TPR-FPR",judul='Log loss dan Youden J '+flag(0)),
  rumus(r"\text{Ordinal: } p_1=P(Y\le1),\ p_2=P(Y\le2)-P(Y\le1),\ p_3=1-P(Y\le2)\ \text{sebagai skor ROC tiap kategori}",judul='Skor ROC model ordinal '+flag(0)),
  tab(['AUC','0,9–1','0,8–0,9','0,7–0,8','0,6–0,7','0,5'],[['Kategori','Sangat baik','Baik','Cukup','Lemah','Acak']],judul='Kategori AUC '+flag(1))]})

B7=[{'id':'kilat','judul':'Jalur kilat saat ujian','meta':'Urutan kerja minimal, angka kunci, kesalahan paling sering',
 'kenapa':"<p>Soal EAS biasanya satu data dipakai dari awal sampai akhir. <span class=\"mark\">Urutan di bawah meminimalkan bolak-balik antara SPSS dan Excel</span>.</p>",
 'blok':[
  tab(['No','Kerjakan','Menu','Ambil dari output','Dibawa ke'],[
   ['1','Impor dan Variable View','File > Import Data > Excel','Values dan Measure terisi','Semua langkah'],
   ['2','Deskriptif','Frequencies Y, Means X numerik by Y','Frekuensi, %, rata-rata','Lembar jawaban'],
   ['3','Independensi','Crosstabs semua X kategorik × Y, Row %, Chi-square, Expected','Pearson Chi-Square, Sig.','Lembar jawaban'],
   ['4a','Multinomial','Regression > Multinomial Logistic, Statistics lengkap, Save EST dan PRE','Model Fitting, LR Tests, Parameter Estimates, Goodness-of-Fit, Pseudo R², Classification','Template'],
   ['4b','Ordinal','Regression > Ordinal, Output centang parallel lines dan Save','Model Fitting, Parameter Estimates, Goodness-of-Fit, Pseudo R², Parallel Lines','Template'],
   ['5','Model terbaik','Ulangi tanpa prediktor tidak signifikan','Tabel model akhir','Lembar jawaban'],
   ['6','OR dan prediksi','Excel, sheet Prediksi Multinom atau Ordinal','Exp(B), peluang, kategori','Lembar jawaban'],
   ['7','Evaluasi','Tempel Y + EST ke sheet K sesuai jumlah kategori','Confusion matrix, metrik, threshold, AUC','Lembar jawaban'],
   ['8','Cek AUC','Analyze > Classify > ROC Curve per kategori','Area','Cocokkan dengan template']],kiri=[1,2,3],judul='Urutan kerja'),
  tab(['Angka kunci','Moda (multinomial)','Pengiriman (ordinal)'],[
   ['n dan distribusi Y','450 · 158/177/115','200 · 62/75/63'],['G model akhir',f"{a(MN['spss']['G'])}, df 8",f"{a(OR['G'])}, df 3"],['Prediktor dibuang','X4 (LR Sig. 0,609)','Tidak ada'],
   ['Nagelkerke R²',a(MN['spss']['nag']),a(OR['nag'])],['Uji khas','Deviance Sig. 0,999','Garis sejajar Sig. '+a(OR['pl']['p'])],['Accuracy',a(EVm['agg']['acc']),a(EVo['agg']['acc'])],
   ['Macro F1',a(EVm['agg']['macro_f1']),a(EVo['agg']['macro_f1'])],['AUC lengkap per kategori',' / '.join(a(t['auc']) for t in EVm['thr']),' / '.join(a(t['auc']) for t in EVo['thr'])],
   ['Prediksi soal','500 km, curah, mendesak → Kapal (0,765)','X1 60, X2 5, Express → Cepat (0,657)']],kiri=[1,2],judul='Angka untuk cek cepat'),
  jebak(['Mengurangkan −2LL dua run NOMREG berbeda. Pakai tabel Likelihood Ratio Tests.','Membuang prediktor multinomial karena satu Wald tidak signifikan. Pakai uji LR.','Lupa tanda minus di model ordinal SPSS, θ − η.','Mencari Exp(B) di output PLUM. Hitung sendiri dengan EXP.','Uji garis sejajar dan uji kesesuaian dibaca terbalik. Keduanya berharap Sig. > 0,05.','Tertukar baris dan kolom confusion matrix, FN dan FP ikut tertukar.','Lupa titik (0,0) dan (1,1) saat menghitung AUC trapesium.','Value of State Variable di ROC Curve tidak sama dengan kode kategori positif.']),
  kartu('Template kalimat jawaban',ul(['<b>Uji serentak</b>, "Karena G = … > χ²(0,05; df) = … (Sig. < 0,05), H0 ditolak. Minimal ada satu prediktor yang berpengaruh terhadap …"',
   '<b>Uji parsial</b>, "X… signifikan karena Wald/LR = … > … (Sig. … < 0,05)."',
   '<b>Garis sejajar</b>, "Karena Sig. … > 0,05, H0 gagal ditolak sehingga asumsi proportional odds terpenuhi."',
   '<b>OR multinomial</b>, "Odds memilih [kategori] dibanding [referensi] untuk [kategori X] adalah … kali odds [referensi X], variabel lain tetap."',
   '<b>OR ordinal</b>, "Setiap kenaikan 1 satuan X…, odds berada pada kategori yang lebih tinggi menjadi … kali."',
   '<b>Evaluasi</b>, "Akurasi model …, di atas baseline …. Kategori … paling baik dikenali (F1 …), kategori … paling sulit (F1 …). AUC … termasuk kategori …"']),'catat')]}]
