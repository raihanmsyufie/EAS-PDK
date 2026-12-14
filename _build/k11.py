# ================= KARTU CARA BACA (babak 3) dan template K2-K5 =================
CACHE=json.load(open('/home/claude/eas/_build/nilai_cache2.json'))
def baca(rows,judul='Cara baca'):
    return kartu(judul,tabhtml(['Yang dilihat','Artinya','Cara menilai'],rows,kiri=[0,1,2]),'baca')
def sisip(lid,blok,sebelum='catat'):
    for l in B3:
        if l['id']==lid:
            for i,b in enumerate(l['blok']):
                if b.get('kelas')==sebelum: l['blok'][i:i]=blok if isinstance(blok,list) else [blok]; return
            l['blok']+= blok if isinstance(blok,list) else [blok]; return
prop=[p['n']/200 for p in per]
def otomatis(keys,judul='Kalimat otomatis dari template (sheet K3)'):
    return kartu(judul,ul([CACHE[k].replace('.',',') if False else CACHE[k] for k in keys])+"<p class='j' style='margin-top:8px'>Excel menulis desimal dengan titik. Saat disalin ke lembar jawaban, ganti titik desimal menjadi koma.</p>",'catat')

sisip('ev-1',baca([
 ['Sel diagonal','Banyak observasi yang tertebak benar di tiap kategori','Bandingkan dengan total barisnya. Diagonal Lambat 35 dari 62, Normal 40 dari 75, Cepat 36 dari 63.'],
 ['Total baris','Banyak observasi yang aktualnya kategori itu','Dasar pembagi recall. Kalau satu baris jauh lebih besar dari baris lain, data timpang.'],
 ['Total kolom','Banyak observasi yang diprediksi masuk kategori itu','Dasar pembagi precision. Kolom Normal 88 lebih besar dari baris Normal 75, jadi model terlalu sering menebak Normal.'],
 ['Sel di luar diagonal','Pasangan kategori yang tertukar','Cari sel terbesar. Lambat yang ditebak Normal (25) dan Cepat yang ditebak Normal (23) adalah kesalahan utama.'],
 ['Kesalahan loncat (ordinal)','Kategori ujung ditebak kategori ujung lain','Lambat ditebak Cepat hanya 2 dan Cepat ditebak Lambat 4. Kesalahan menumpuk di kategori tetangga, tanda model menangkap urutan.'],
 ['Kolom berisi 0 semua','Kategori itu tidak pernah diprediksi','Recall, precision, dan F1 kategori itu otomatis 0.']]))
sisip('ev-2',[baca([
 ['Recall','Dari observasi yang benar-benar kategori k, berapa bagian yang tertangkap','Bandingkan dengan proporsi kategori itu (recall kalau menebak acak). Di bawah 0,5 berarti lebih banyak yang terlewat daripada yang tertangkap. Dipentingkan kalau melewatkan kategori k merugikan.'],
 ['Specificity','Dari observasi yang bukan k, berapa bagian yang tidak salah dicap k','Rendah berarti model sering mencap kategori lain sebagai k. Specificity Normal 0,616 karena 48 observasi Lambat dan Cepat ditebak Normal.'],
 ['Precision','Dari observasi yang diprediksi k, berapa bagian yang benar','Bandingkan dengan proporsi kategori itu. Di bawah 0,5 berarti lebih dari setengah prediksi k salah. Dipentingkan kalau tindak lanjut tiap prediksi k mahal.'],
 ['F1','Keseimbangan recall dan precision dalam satu angka','Turun tajam kalau salah satunya kecil. 0 berarti kategori itu tidak pernah tertebak. Dipakai untuk mencari kategori yang paling mudah dan paling sulit dikenali.'],
 ['Balanced','Rata-rata recall dan specificity','0,5 berarti setara tebakan acak untuk kategori itu, 1 berarti sempurna.']]),
 tab(['Kategori','Proporsi (patokan acak)','Recall','Precision','Dibanding acak'],[[p['kelas'],a(prop[k]),a(p['rec']),a(p['pre']),f"recall {a(p['rec']/prop[k],2)} kali, precision {a(p['pre']/prop[k],2)} kali"] for k,p in enumerate(per)],judul='Patokan pembanding, tebakan acak'),
 otomatis(['K3!AA11','K3!AA12','K3!AA13'])])
sisip('ev-3',[baca([
 ['Accuracy','Bagian seluruh observasi yang tertebak benar','Selalu bandingkan dengan baseline. Accuracy tinggi belum tentu bagus kalau baseline juga tinggi.'],
 ['Baseline','Accuracy kalau selalu menebak kategori terbanyak','Selisih accuracy dan baseline adalah tambahan yang benar-benar dibawa model. Di sini 55,5% − 37,5% = 18 poin persen.'],
 ['Macro','Rata-rata biasa metrik tiap kategori','Paling tepat untuk data timpang, karena kategori kecil berbobot sama dengan kategori besar.'],
 ['Weighted','Rata-rata dibobot banyak observasi aktual','Weighted jauh di atas macro berarti kinerja ditopang kategori besar dan kategori kecil masih lemah. Keduanya mirip berarti kinerja merata.'],
 ['Micro','Gabungan TP dan FP semua kategori','Pada klasifikasi satu label nilainya selalu sama dengan accuracy, jadi tidak menambah informasi baru.'],
 ['Log loss','Rata-rata hukuman untuk peluang yang diberikan ke kategori aktual','Makin kecil makin baik. Harus lebih kecil dari baseline (peluang = proporsi kelas). Batas atas tebakan merata adalah ln K = 1,099 untuk K = 3.'],
 ['Rasio imbalance','n kategori terbesar dibagi n terkecil','Patokan praktis, rasio 3 : 1 ke atas berarti timpang sehingga accuracy tidak cukup dilaporkan sendiri.']]),
 otomatis(['K3!R18','K3!R24','K3!AA14','K3!AA15','K3!R25'])])
sisip('ev-4',baca([
 ['TP dan FN','Positif yang lolos dan yang tidak lolos threshold','TP + FN selalu sama dengan n positif (62 untuk Lambat).'],
 ['FP dan TN','Negatif yang lolos dan yang tidak lolos threshold','FP + TN selalu sama dengan n negatif (138 untuk Lambat).'],
 ['TPR','Bagian positif yang tertangkap pada threshold itu','Sama dengan recall versi threshold. Threshold 0,5 menangkap 46,8% pengiriman Lambat.'],
 ['FPR','Bagian negatif yang salah dicap positif','1 − specificity. Threshold 0,5 salah mencap 12,3% pengiriman bukan Lambat.']]))
sisip('ev-5',[baca([
 ['Kolom TPR dari atas ke bawah','Threshold turun, lebih banyak observasi dianggap positif','TPR tidak pernah turun. Kenaikan tajam di satu baris berarti banyak skor positif menumpuk di sekitar threshold itu.'],
 ['Kolom FPR','Harga yang dibayar untuk TPR yang naik','Bandingkan kenaikan TPR dan FPR antarbaris. Lambat 0,3 ke 0,2 menaikkan TPR 0,161 tetapi FPR 0,152.'],
 ['TP = 0 dan FP = 0','Tidak ada observasi yang peluangnya melewati threshold','Titik itu berimpit di (0,0). Normal mulai threshold 0,5 ke atas karena peluang Normal paling tinggi 0,49.'],
 ['Precision','Ketepatan prediksi positif di threshold itu','Biasanya naik saat threshold naik, tetapi bisa melompat kalau TP + FP sangat kecil. Baca bersama TP dan FP-nya.'],
 ['Youden J','TPR − FPR','Paling besar berarti titik paling jauh di atas garis acak. Dipakai untuk memilih threshold di langkah 3.7.']]),
 otomatis(['K3!P49','K3!P64','K3!P79'],'Kalimat otomatis tiap blok threshold (sheet K3)')])
sisip('ev-6',[baca([
 ['Bentuk kurva','Seberapa cepat TPR naik dibanding FPR','Makin menempel ke pojok kiri atas makin baik. Kurva Normal dekat garis diagonal, kurva Cepat paling tinggi.'],
 ['Garis diagonal','Model acak, AUC 0,5','Kurva di bawah diagonal berarti skor terbalik, biasanya salah isi Value of State Variable.'],
 ['AUC','Peluang skor kategori k lebih tinggi untuk observasi k daripada observasi lain','AUC 0,819 untuk Cepat berarti 81,9% pasangan (Cepat, bukan Cepat) diurutkan benar. Kategori 0,9 ke atas sangat baik, 0,8 baik, 0,7 cukup, 0,6 lemah, 0,5 acak.'],
 ['AUC trapesium vs lengkap','Trapesium hanya memakai 9 threshold','Selisih kecil wajar. Untuk kesimpulan pakai AUC lengkap, trapesium untuk menjawab soal yang meminta threshold 0,1 sampai 0,9.'],
 ['Kurva macro','Rata-rata TPR dan FPR semua kategori','Ringkasan satu angka untuk model, tetapi bisa menyembunyikan satu kategori yang lemah. Laporkan per kategori juga.'],
 ['AUC tinggi tetapi recall rendah','Urutan skor sudah benar, threshold yang terlalu tinggi','Masalahnya di titik potong, bukan di model. Turunkan threshold untuk kategori itu.']]),
 otomatis(['K3!V30','K3!V31','K3!V32','K3!V33','K3!P94'])])
sisip('ev-7',baca([
 ['Threshold J maksimum','Titik dengan selisih TPR dan FPR terbesar','Pilihan netral kalau biaya salah tangkap dan biaya terlewat dianggap sama.'],
 ['Threshold F1 maksimum','Titik dengan keseimbangan precision dan recall terbaik','Pilihan kalau yang penting ketepatan prediksi positif sekaligus tangkapannya.'],
 ['Biaya kesalahan','c<sub>FN</sub> × FN + c<sub>FP</sub> × FP','Kalau soal memberi biaya, hitung total biaya tiap threshold dan pilih yang terkecil.'],
 ['Threshold rendah','Recall tinggi, FP banyak','Cocok untuk deteksi dini (pengiriman Lambat yang perlu dipantau).'],
 ['Threshold tinggi','Precision tinggi, banyak yang terlewat','Cocok kalau tindak lanjut tiap prediksi positif mahal.']]))
moda_par=("Model multinomial moda mengklasifikasikan "+pc(am['acc'])+" pengiriman dengan benar, "+a((am['acc']-am['base'])*100,1)+" poin persen di atas baseline "+pc(am['base'])+
 " (selalu menebak Kapal). Kapal paling mudah dikenali (recall "+a(pm[1]['rec'])+", F1 "+a(pm[1]['f1'])+"), sedangkan Kereta paling sering terlewat (recall "+a(pm[0]['rec'])+") karena 59 pengiriman Kereta ditebak Kapal. "
 "Macro F1 "+a(am['macro_f1'])+" dan weighted F1 "+a(am['w_f1'])+" hampir sama sehingga kinerja relatif merata. AUC lengkap Kereta "+a(tm[0]['auc'])+" (cukup), Kapal "+a(tm[1]['auc'])+" (cukup), dan Truk "+a(tm[2]['auc'])+" (baik). Log loss "+a(am['logloss'])+" lebih kecil dari baseline "+a(am['logloss_base'])+".")
sisip('ev-8',kartu('Contoh paragraf interpretasi lengkap',f"<p class='j'>{moda_par}</p>",'catat'))

# ---- ganti ev-9
pos=[]
for K in (2,3,4,5):
    C0=9+2*K; col=lambda c: cn(c)
    pos.append([f'K{K}',f'B{8+2*K} sampai {col(1+K)}{8+2*K}',f'{col(C0)}2',f'{col(C0)}{6+K}',f'{col(C0)}{11+2*K}',f'{col(C0)}{22+2*K}',f'{col(C0)}{26+3*K}',f'{col(C0)}{26+18*K}'])
for l in B3:
    if l['id']=='ev-9':
        l['judul']='Template evaluasi K = 2 sampai 5, sekali tempel'
        l['meta']='Pilih sheet sesuai jumlah kategori Y'
        l['kenapa']="<p>Soal bisa memakai respons dengan 2, 3, 4, atau 5 kategori. <span class=\"mark\">Template punya satu sheet per jumlah kategori dengan susunan yang sama, jadi cara kerjanya tidak berubah</span>. Tiap sheet juga menulis kalimat interpretasi sendiri dari angka yang keluar.</p>"
        l['blok']=[{'t':'unduh','judul':'Template EAS PDK','html':"<p class='j'>Sheet K2 berisi contoh data churn (biner), K3 data pengiriman, K4 dan K5 data simulasi. Angka K3 sama persis dengan halaman ini.</p>",'href':'Template%20EAS%20PDK.xlsx','label':'Unduh Template EAS PDK.xlsx','nama':'Template EAS PDK.xlsx'},
          kartu('Urutan kerja',ol(['Hitung banyak kategori Y, lalu buka sheet K2, K3, K4, atau K5.','Di SPSS, jalankan model dengan Save peluang. NOMREG dan PLUM menulis EST1_1 sampai ESTK_1. Binary Logistic menulis PRE_1, jadi EST1 = 1 − PRE_1 dan EST2 = PRE_1.','Isi kode kategori dan nama kategori di blok Parameter, urut sama dengan EST1, EST2, dan seterusnya.','Hapus contoh di kolom Y dan EST, lalu tempel kolom Y dan EST dari Data View ke sel pertama data.','Salin angka dan kolom Interpretasi otomatis ke lembar jawaban. Ganti titik desimal menjadi koma.','Kalau threshold soal berbeda, ganti angka di sel kuning tiap blok threshold.'])),
          tab(['Sheet','Tempel Y dan EST di','Confusion matrix','Metrik per kategori','Ringkasan','AUC lengkap','Blok threshold pertama','Blok macro'],pos,judul='Peta sel tiap sheet'),
          tab(['Bagian','Kalimat yang ditulis template'],[['Metrik per kategori','Recall, precision, F1 dengan angka asalnya, plus tanda kalau lebih banyak terlewat atau lebih dari setengah prediksi salah'],['Baris macro dan weighted','Perbandingan macro dan weighted, kategori paling mudah dan paling sulit'],['Ringkasan','Accuracy, error, perbandingan dengan baseline, rasio imbalance, log loss'],['AUC lengkap','Kategori AUC dan arti peluangnya, rata-rata AUC'],['Tiap blok threshold','Perubahan TPR dan FPR, threshold J maksimum, AUC trapesium'],['Blok macro','AUC macro trapesium dan lengkap']],kiri=[0,1],judul='Kalimat otomatis'),
          kartu('Cara bikin dari nol untuk K berapa pun',ul(['Kolom EST bertambah sesuai K. Kolom Y ke- tetap <code>=MATCH(B14,daftar_kode,0)</code>.','Prediksi ke- memakai <code>=MATCH(MAX(EST),EST,0)</code> di rentang EST1 sampai ESTK.','Confusion matrix K × K, satu COUNTIFS per sel dengan pasangan urutan (a, b).','Blok threshold disalin K kali, hanya sel kategori ke- yang diganti. INDEX(EST,0,k) otomatis mengambil kolom ke-k.','Rumus metrik, macro, weighted, dan AUC peringkat tidak berubah.'])),
          jebak(['Urutan kolom EST harus sama dengan urutan kode di blok Parameter.','K2 dari Binary Logistic, kolom PRE_1 adalah peluang kategori kode 1 (EST2), bukan kode 0.','Kalau data lebih dari 2000 baris, tarik rumus data ke bawah dan perluas rentang COUNTIFS.'])]
