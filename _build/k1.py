# ================= BABAK 0 =================
def fnum(x): 
    return str(int(x)) if float(x).is_integer() else f"{x:g}"
rows_moda=[[fnum(v) for v in r] for r in MN['data']]
rows_kirim=[[fnum(v) for v in r] for r in OR['data']]
rows_kirim_est=[[fnum(OR['data'][i][0])]+[f"{p:.6f}" for p in OR['P'][i]] for i in range(len(OR['data']))]
rows_moda_est=[[fnum(MN['data'][i][0])]+[f"{p:.6f}" for p in MN['P'][i]] for i in range(len(MN['data']))]
B0=[]
B0.append({'id':'peta','judul':'EAS PDK, dari model multinomial dan ordinal sampai ROC di Excel','meta':'Open SPSS dan Excel · cheat sheet bebas · data latihan dan template ada di halaman ini',
 'kenapa':"<p>Materi setelah regresi logistik biner bercerita tentang respons yang punya <b>lebih dari dua kategori</b>. Kalau kategorinya setara (moda Kereta, Kapal, Truk) dipakai regresi logistik multinomial. Kalau kategorinya berurutan (Lambat, Normal, Cepat) dipakai regresi logistik ordinal. "
 "<span class=\"mark\">Dua model itu sama-sama berakhir di peluang tiap kategori, dan peluang itulah yang dibawa ke Excel untuk dievaluasi</span>, mulai dari confusion matrix 3×3 sampai kurva ROC dengan threshold 0,1 sampai 0,9.</p>",
 'blok':[
  alur([{'b':'1. Multinomial','isi':'Data moda 450 pengiriman, NOMREG di SPSS.','small':'Hasil dibawa: B tiap logit, EST1 sampai EST3'},
        {'b':'2. Ordinal','isi':'Data pengiriman 200 observasi, PLUM di SPSS.','small':'Hasil dibawa: θ, B, EST1 sampai EST3'},
        {'b':'3. Evaluasi','isi':'Confusion matrix, metrik, threshold, ROC, AUC.','small':'Dikerjakan di Excel dari kolom EST'},
        {'b':'4 dan 5. Ringan','isi':'Biner dan balancing untuk jaga-jaga.','small':'Jalur kilat dan konsep'}]),
  tab(['Babak','Isi','Software','Hasil yang dibawa ke babak berikutnya'],[
   ['1 Multinomial','Deskriptif, uji independensi, estimasi, uji serentak, uji parsial LR dan Wald, kesesuaian, OR, prediksi','SPSS, Excel untuk prediksi','EST1_1 sampai EST3_1 model moda'],
   ['2 Ordinal','Deskriptif, uji independensi, estimasi, uji serentak, Wald, kesesuaian, garis sejajar, OR, prediksi','SPSS, Excel untuk prediksi','EST1_1 sampai EST3_1 model pengiriman'],
   ['3 Evaluasi','Confusion matrix, metrik per kategori, macro, weighted, micro, threshold 0,1 sampai 0,9, ROC, AUC','Excel, SPSS ROC Curve untuk cek','Angka evaluasi akhir'],
   ['4 Biner','Jalur kilat Binary Logistic dan evaluasi 2×2','SPSS, Excel','–'],
   ['5 Balancing','Undersampling, oversampling, SMOTE, kenapa AUC tetap','Konsep, SPSS','–']],kiri=[1,3],judul='Alur antarbabak'),
  kartu('Cara pakai halaman ini',ul(['Tiap langkah dibuka cerita singkat, lalu kartu <b>Soal</b> dengan butir yang sedang dikerjakan distabilo.',
   'Klik-klikan SPSS ditulis sebagai tiruan dialog. Isian bernomor dijelaskan di bawah dialog.',
   'Tiruan sheet Excel bisa diklik. Sel bertanda titik berisi rumus, kliknya menampilkan rumus dan logikanya di bar rumus. Saklar <b>Tampilkan rumus</b> di atas menampilkan semua rumus sekaligus, saklar <b>Koma / Titik koma</b> mengganti pemisah argumen.',
   'Hasil yang dipakai langkah berikutnya ditampilkan lagi di kartu <b>Bawaan</b>, jadi tidak perlu pindah halaman untuk mencari angka.',
   'Data latihan bisa disalin dengan satu tombol di langkah <b>Data latihan dan template</b>, dan template Excel bisa diunduh di sana juga.']),'catat'),
  tab(['Sheet','Isi','Dipakai di'],[
   ['K2, K3, K4, K5','Satu sheet per jumlah kategori Y. Tempel Y dan EST, keluar confusion matrix, metrik per kategori, macro, weighted, micro, log loss, AUC lengkap, tabel threshold 0,1 sampai 0,9 tiap kategori, blok macro, grafik ROC, dan kalimat interpretasi otomatis','Babak 3'],
   ['Prediksi Multinom','Isi B tiap logit dan nilai X. Keluar η, peluang tiap kategori, dan prediksi','Langkah 1.9'],
   ['Prediksi Ordinal','Isi θ, B, dan nilai X. Keluar peluang kumulatif, peluang tiap kategori, dan prediksi','Langkah 2.9'],
   ['Biner','Isi TP, FN, FP, TN. Keluar semua metrik 2×2','Babak 4']],kiri=[1],judul='Rencana buku kerja (template Excel)'),
  kartu('Konvensi yang dipakai',ul(['Prediksi kelas = kategori dengan peluang terbesar, sama dengan PRE_1 di SPSS.',
   'Pada threshold, observasi dihitung positif kalau <b>p &gt; threshold</b>, sama dengan file latihan kelas. Bedanya dengan p ≥ threshold hanya muncul kalau ada peluang yang persis sama dengan threshold.',
   'Kategori referensi respons multinomial = kategori terakhir (Truk). Referensi prediktor kategorik = kategori terakhir, sesuai bawaan SPSS.',
   'Model ordinal SPSS ditulis logit P(Y ≤ j) = θj − (β1X1 + … + βpXp).',
   'Angka di teks memakai koma desimal, angka di tiruan sheet memakai titik seperti tampilan Excel.']),'catat')]})
B0.append({'id':'data','judul':'Data latihan dan template','meta':'Salin, tempel, simpan, impor ke SPSS',
 'kenapa':"<p>Semua angka di halaman ini berasal dari dua data berikut. <span class=\"mark\">Data disalin sekali, disimpan sebagai file Excel, lalu dibuka di SPSS</span>, supaya hasil klik-klikan di laptop bisa langsung dicocokkan dengan angka di tiap langkah.</p>",
 'blok':[
  {'t':'unduh','judul':'Template Excel EAS','html':"<p class='j'>Satu file berisi sheet K3, Prediksi Multinom, Prediksi Ordinal, dan Biner. Isinya contoh data pengiriman yang sudah terhitung. Untuk soal baru, cukup hapus kolom B sampai E di sheet K3 lalu tempel Y dan EST dari SPSS.</p>",'href':'Template%20EAS%20PDK.xlsx','label':'Unduh Template EAS PDK.xlsx','nama':'Template EAS PDK.xlsx'},
  {'t':'salin','id':'d-moda','judul':'Data 1 · moda pengiriman (450 baris, multinomial)','ket':'Kode Y_Moda 0 Kereta, 1 Kapal, 2 Truk. X2 0 Mudah Rusak, 1 Curah, 2 Umum. X3 0 Mendesak, 1 Reguler. X4 0 Menengah, 1 Besar, 2 Kecil.','head':['Y_Moda','X1_Jarak_km','X2_Jenis_Barang','X3_Urgensi','X4_Ukuran_Perusahaan'],'rows':rows_moda},
  {'t':'salin','id':'d-kirim','judul':'Data 2 · ketepatan waktu pengiriman (200 baris, ordinal)','ket':'Kode Y 1 Lambat, 2 Normal, 3 Cepat. X3 0 Reguler, 1 Express.','head':['Y','X1','X2','X3'],'rows':rows_kirim},
  dialog('Import Data dari Excel','File > Import Data > Excel',[
   {'l':'Worksheet','v':'Sheet1 [A1:E451]','a':'Tempel hasil salinan di sel A1 Excel, simpan sebagai .xlsx, lalu pilih file itu. Rentang terbaca otomatis.'},
   {'cek':True,'l':'Read variable names from first row of data','a':'Baris pertama berisi nama variabel, jadi kolom langsung bernama Y_Moda, X1_Jarak_km, dan seterusnya.'},
   {'l':'Percentage of values that determine data type','v':'95'}],['OK','Cancel']),
  tab(['Variabel','Measure','Values (kode = label)'],[
   ['Y_Moda','Nominal','0 = Kereta, 1 = Kapal, 2 = Truk'],['X1_Jarak_km','Scale','–'],['X2_Jenis_Barang','Nominal','0 = Mudah Rusak, 1 = Curah, 2 = Umum'],
   ['X3_Urgensi','Nominal','0 = Mendesak, 1 = Reguler'],['X4_Ukuran_Perusahaan','Nominal','0 = Menengah, 1 = Besar, 2 = Kecil'],
   ['Y (data 2)','Ordinal','1 = Lambat, 2 = Normal, 3 = Cepat'],['X1, X2 (data 2)','Scale','–'],['X3 (data 2)','Nominal','0 = Reguler, 1 = Express']],kiri=[2],judul='Variable View setelah impor'),
  kartu('Kenapa Values perlu diisi',"<p class='j'>Tanpa label, output SPSS hanya menampilkan kode seperti [X2_Jenis_Barang=.00]. Dengan label, baris output langsung terbaca Mudah Rusak, dan risiko salah membaca kategori referensi berkurang. Measure juga menentukan apakah variabel bisa dimasukkan ke kotak Factor atau Covariate tanpa peringatan.</p>"),
  {'t':'salin','id':'d-kirim-est','judul':'Cadangan · Y dan EST model ordinal (untuk babak 3)','ket':'Hasil Save PLUM di langkah 2.4. Dipakai kalau ingin langsung latihan evaluasi tanpa menjalankan SPSS.','head':['Y','EST1_1','EST2_1','EST3_1'],'rows':rows_kirim_est,'tampil':5},
  {'t':'salin','id':'d-moda-est','judul':'Cadangan · Y dan EST model multinomial (untuk langkah 3.8)','ket':'Hasil Save NOMREG model akhir di langkah 1.10.','head':['Y_Moda','EST1_1','EST2_1','EST3_1'],'rows':rows_moda_est,'tampil':5}]})
