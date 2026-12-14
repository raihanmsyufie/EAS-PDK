from xlsxwriter.utility import xl_col_to_name as cn
exec(open('k0.py').read())
for f in ['k1','k2','k3','k4','k5','k6','k7','k8','k9','k10','k11']: exec(open(f+'.py').read())
K={'kode':'pdk-eas','merek':'Panduan EAS PDK','babak':[
 {'judul':'Mulai di sini','nomor':'','langkah':B0},
 {'judul':'1. Regresi logistik multinomial','nomor':'1','langkah':B1},
 {'judul':'2. Regresi logistik ordinal','nomor':'2','langkah':B2},
 {'judul':'3. Evaluasi model multiclass','nomor':'3','langkah':B3},
 {'judul':'4. Biner (jaga-jaga)','nomor':'4','langkah':B4},
 {'judul':'5. Balancing (jaga-jaga)','nomor':'5','langkah':B5},
 {'judul':'6. Cheat sheet','nomor':'6','langkah':B6},
 {'judul':'7. Jalur kilat','nomor':'','langkah':B7}]}
open('/home/claude/eas/web/konten.js','w').write('window.KONTEN = '+json.dumps(K,ensure_ascii=False)+';\n')
print(sum(len(b['langkah']) for b in K['babak']), 'langkah')
