import xlsxwriter, json, sys, os
from xlsxwriter.utility import xl_rowcol_to_cell as rc, xl_col_to_name as cn
H=json.load(open('hasil.json'))
VAL=json.load(open('nilai_cache.json')) if os.path.exists('nilai_cache.json') else {}
OUT=sys.argv[1] if len(sys.argv)>1 else 'Template EAS PDK.xlsx'
FONT='Aptos Narrow'
wb=xlsxwriter.Workbook(OUT,{'default_format_properties':{'font_name':FONT,'font_size':12},'use_future_functions':True})
_c={}
def F(bold=False,num=None,fill=None,align='center',border=1):
    k=(bold,num,fill,align,border)
    if k not in _c:
        d={'border':border,'bold':bold,'align':align,'valign':'vcenter'}
        if num: d['num_format']=num
        if fill: d.update({'pattern':1,'bg_color':fill})
        _c[k]=wb.add_format(d)
    return _c[k]
KUN='#FFF2CC'; HIJ='#E2EFDA'; BIR='#DDEBF7'; ORA='#FCE4D6'
N3='0.000'
def fx(ws,sh,ref,f,fmt):
    v=VAL.get(sh+'!'+ref)
    if v is None: ws.write_formula(ref,f,fmt)
    else: ws.write_formula(ref,f,fmt,v)
def textbox(ws,row,col,text,width=440):
    lines=sum(max(1,-(-len(l)//64)) for l in text.split('\n'))
    ws.insert_textbox(row,col,text,{'width':width,'height':lines*21+14,'object_position':2,
        'font':{'name':FONT,'size':12,'color':'black'},'line':{'color':'black','width':0.75},'fill':{'color':'white'},'align':{'vertical':'top'}})
def note(ws,ref,t): ws.write_comment(ref,t,{'font_name':FONT,'font_size':12,'x_scale':1.8,'y_scale':1.4})
def judul(ws,r,c1,c2,t,formula=None,sh=None):
    ws.merge_range(r,c1,r,c2,'' if formula else t,F(True))
    if formula: fx(ws,sh,rc(r,c1),formula,F(True))

# ================= Sheet Evaluasi =================
S='Evaluasi'; ws=wb.add_worksheet(S); ws.set_default_row(15.75)
O=H['or']; R0,R1=13,2012  # baris 0-based (Excel 14..2013)
rng=lambda col: f'${col}$14:${col}$2013'
judul(ws,1,1,3,'Parameter')
for j,h in enumerate(['Parameter','Nilai','Keterangan']): ws.write(2,1+j,h,F(True))
kode=[1,2,3]; nama=['Lambat','Normal','Cepat']
par=[('Kode kategori ke-1',kode[0],'kode Y di SPSS'),('Kode kategori ke-2',kode[1],'kode Y di SPSS'),('Kode kategori ke-3',kode[2],'kode Y di SPSS'),
     ('Nama kategori ke-1',nama[0],'label'),('Nama kategori ke-2',nama[1],'label'),('Nama kategori ke-3',nama[2],'label')]
for i,(a,b,c) in enumerate(par):
    ws.write(3+i,1,a,F()); ws.write(3+i,2,b,F(fill=HIJ)); ws.write(3+i,3,c,F(align='left'))
ws.write(9,1,'n (banyak data)',F()); fx(ws,S,'C10','=COUNT(B14:B2013)',F(fill=BIR)); ws.write(9,3,'dihitung',F(align='left'))
note(ws,'C4','Kode ke-1 sampai ke-3 urut sama dengan kolom EST1, EST2, EST3. Dipakai di kolom F (Y ke-).')
note(ws,'C10','Dipakai di Accuracy, Weighted, Baseline, Log loss, dan n negatif tiap blok threshold.')
judul(ws,11,1,13,'Data (tempel Y dan EST dari SPSS ke kolom B sampai E, kolom F sampai N terisi sendiri)')
hd=['Y (kode)','EST1','EST2','EST3','Y ke-','Prediksi ke-','Prediksi','Benar','p aktual','−ln p','Peringkat 1','Peringkat 2','Peringkat 3']
for j,h in enumerate(hd): ws.write(12,1+j,h,F(True))
data=O['data']; P=O['P']
for i in range(R1-R0+1):
    r=R0+i; e=r+1
    if i<len(data):
        ws.write_number(r,1,data[i][0],F()); 
        for k in range(3): ws.write_number(r,2+k,round(P[i][k],6),F(num='0.000000'))
    else:
        ws.write_blank(r,1,None,F());
        for k in range(3): ws.write_blank(r,2+k,None,F(num='0.000000'))
    f=[f'=IF(B{e}="","",MATCH(B{e},$C$4:$C$6,0))',
       f'=IF(B{e}="","",MATCH(MAX(C{e}:E{e}),C{e}:E{e},0))',
       f'=IF(B{e}="","",INDEX($C$7:$C$9,G{e}))',
       f'=IF(B{e}="","",IF(F{e}=G{e},1,0))',
       f'=IF(B{e}="","",INDEX(C{e}:E{e},F{e}))',
       f'=IF(B{e}="","",-LN(J{e}))',
       f'=IF(B{e}="","",RANK.AVG(C{e},C$14:C$2013,1))',
       f'=IF(B{e}="","",RANK.AVG(D{e},D$14:D$2013,1))',
       f'=IF(B{e}="","",RANK.AVG(E{e},E$14:E$2013,1))']
    fm=[F(fill=HIJ),F(),F(),F(),F(num='0.000000'),F(num='0.0000'),F(num='0.0'),F(num='0.0'),F(num='0.0')]
    for j,(ff,fmt) in enumerate(zip(f,fm)):
        ref=rc(r,5+j)
        if i<len(data): fx(ws,S,ref,ff,fmt)
        else: ws.write_formula(ref,ff,fmt,'')
ws.set_column('B:B',10); ws.set_column('C:E',10); ws.set_column('F:G',11); ws.set_column('H:H',10); ws.set_column('I:I',7); ws.set_column('J:K',9); ws.set_column('L:N',11)
# --- Confusion matrix (P..T)
C0=15  # P
judul(ws,1,C0,C0+4,'Confusion matrix (baris aktual, kolom prediksi)')
ws.write(2,C0,'Aktual \\ Prediksi',F(True))
for k in range(3): fx(ws,S,rc(2,C0+1+k),f'=C{7+k}',F(True))
ws.write(2,C0+4,'Total',F(True))
for a in range(3):
    r=3+a; fx(ws,S,rc(r,C0),f'=C{7+a}',F(True))
    for b in range(3):
        fx(ws,S,rc(r,C0+1+b),f'=COUNTIFS({rng("F")},{a+1},{rng("G")},{b+1})',F(fill=HIJ if a==b else None))
    fx(ws,S,rc(r,C0+4),f'=SUM({rc(r,C0+1)}:{rc(r,C0+3)})',F())
ws.write(6,C0,'Total',F(True))
for b in range(4): fx(ws,S,rc(6,C0+1+b),f'=SUM({rc(3,C0+1+b)}:{rc(5,C0+1+b)})',F(True))
# --- Metrik per kategori, baris 9..
judul(ws,8,C0,C0+10,'Metrik per kategori (one-vs-rest)')
for j,h in enumerate(['Kategori','n aktual','TP','FN','FP','TN','Recall','Specificity','Precision','F1','Balanced']): ws.write(9,C0+j,h,F(True))
diag=['Q4','R5','S6']; coltot=['Q7','R7','S7']
for a in range(3):
    r=10+a; e=r+1
    fx(ws,S,f'P{e}',f'=C{7+a}',F(True)); fx(ws,S,f'Q{e}',f'=T{4+a}',F(fill=BIR))
    fx(ws,S,f'R{e}',f'={diag[a]}',F()); fx(ws,S,f'S{e}',f'=Q{e}-R{e}',F()); fx(ws,S,f'T{e}',f'={coltot[a]}-R{e}',F())
    fx(ws,S,f'U{e}',f'=$C$10-R{e}-S{e}-T{e}',F(fill=BIR))
    fx(ws,S,f'V{e}',f'=R{e}/(R{e}+S{e})',F(num=N3)); fx(ws,S,f'W{e}',f'=U{e}/(U{e}+T{e})',F(num=N3))
    fx(ws,S,f'X{e}',f'=IF(R{e}+T{e}=0,0,R{e}/(R{e}+T{e}))',F(num=N3)); fx(ws,S,f'Y{e}',f'=IF(R{e}=0,0,2*R{e}/(2*R{e}+T{e}+S{e}))',F(num=N3))
    fx(ws,S,f'Z{e}',f'=(V{e}+W{e})/2',F(num=N3))
ws.write('P14','Macro',F(True)); ws.write('P15','Weighted',F(True))
for c in 'VWXYZ':
    fx(ws,S,f'{c}14',f'=AVERAGE({c}11:{c}13)',F(True,N3))
    fx(ws,S,f'{c}15',f'=SUMPRODUCT($Q$11:$Q$13,{c}11:{c}13)/$C$10',F(True,N3,BIR))
for c in 'QRSTU': ws.write_blank(f'{c}14',None,F()); ws.write_blank(f'{c}15',None,F())
# --- Ringkasan
judul(ws,16,C0,C0+1,'Ringkasan model')
rk=[('Accuracy','=SUM(I14:I2013)/$C$10'),('Error rate','=1-Q18'),('Micro F1','=SUM(R11:R13)/(SUM(R11:R13)+SUM(T11:T13))'),
    ('Macro recall','=V14'),('Macro F1','=Y14'),('Weighted F1','=Y15'),('Baseline (tebak kelas terbanyak)','=MAX(Q11:Q13)/$C$10'),
    ('Log loss','=AVERAGE(K14:K2013)'),('Log loss baseline','=-SUMPRODUCT(Q11:Q13/$C$10,LN(Q11:Q13/$C$10))')]
for i,(a,f) in enumerate(rk):
    r=17+i; ws.write(r,C0,a,F(align='left')); fx(ws,S,rc(r,C0+1),f,F(num=N3,fill=BIR if '$C$10' in f else None))
# --- AUC lengkap (peringkat)
judul(ws,27,C0,C0+5,'AUC lengkap per kategori (metode peringkat, sama dengan SPSS ROC Curve)')
for j,h in enumerate(['Kategori','n1 positif','n0 negatif','R1 jumlah peringkat','AUC','Kategori AUC']): ws.write(28,C0+j,h,F(True))
for a in range(3):
    r=29+a; e=r+1; rcol='LMN'[a]
    fx(ws,S,f'P{e}',f'=C{7+a}',F(True)); fx(ws,S,f'Q{e}',f'=Q{11+a}',F(fill=BIR)); fx(ws,S,f'R{e}',f'=$C$10-Q{e}',F(fill=BIR))
    fx(ws,S,f'S{e}',f'=SUMIFS({rng(rcol)},{rng("F")},{a+1})',F(num='0.0'))
    fx(ws,S,f'T{e}',f'=(S{e}-Q{e}*(Q{e}+1)/2)/(Q{e}*R{e})',F(num=N3))
    fx(ws,S,f'U{e}',f'=IF(T{e}>=0.9,"Sangat baik",IF(T{e}>=0.8,"Baik",IF(T{e}>=0.7,"Cukup",IF(T{e}>=0.6,"Lemah","Acak"))))',F())
# --- Threshold blocks
ths=[0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0.1]
blok_start=[]
for a in range(3):
    b0=34+a*15; blok_start.append(b0)
    judul(ws,b0,C0,C0+11,'',formula=f'="Threshold 0,1 sampai 0,9 · positif = "&C{7+a}&", negatif = dua kategori lain"',sh=S)
    ws.write(b0+1,C0,'Kategori ke-',F()); ws.write(b0+1,C0+1,a+1,F(fill=HIJ)); ws.write(b0+1,C0+2,'n positif',F()); fx(ws,S,rc(b0+1,C0+3),f'=Q{11+a}',F(fill=BIR))
    ws.write(b0+1,C0+4,'n negatif',F()); fx(ws,S,rc(b0+1,C0+5),f'=$C$10-{rc(b0+1,C0+3)}',F(fill=BIR))
    ws.write(b0+1,C0+6,'AUC trapesium',F(True)); 
    for j,h in enumerate(['Threshold','TP','FN','FP','TN','TPR (recall)','FPR','Precision','F1','Accuracy','Youden J','Luas trapesium']): ws.write(b0+2,C0+j,h,F(True))
    k=rc(b0+1,C0+1,True,True); npos=rc(b0+1,C0+3,True,True); nneg=rc(b0+1,C0+5,True,True)
    rows=['start']+ths+['end']
    for i,t in enumerate(rows):
        r=b0+3+i; e=r+1
        if t=='start':
            ws.write(r,C0,'titik (0,0)',F()); ws.write(r,C0+1,0,F()); fx(ws,S,rc(r,C0+2),f'={npos}',F()); ws.write(r,C0+3,0,F()); fx(ws,S,rc(r,C0+4),f'={nneg}',F())
        elif t=='end':
            ws.write(r,C0,'titik (1,1)',F()); fx(ws,S,rc(r,C0+1),f'={npos}',F()); ws.write(r,C0+2,0,F()); fx(ws,S,rc(r,C0+3),f'={nneg}',F()); ws.write(r,C0+4,0,F())
        else:
            ws.write_number(r,C0,t,F(num='0.0',fill=KUN))
            fx(ws,S,rc(r,C0+1),f'=COUNTIFS({rng("F")},{k},INDEX($C$14:$E$2013,0,{k}),">"&P{e})',F(fill=KUN))
            fx(ws,S,rc(r,C0+2),f'={npos}-Q{e}',F())
            fx(ws,S,rc(r,C0+3),f'=COUNTIFS(INDEX($C$14:$E$2013,0,{k}),">"&P{e})-Q{e}',F(fill=KUN))
            fx(ws,S,rc(r,C0+4),f'={nneg}-S{e}',F())
        fx(ws,S,f'U{e}',f'=Q{e}/(Q{e}+R{e})',F(num=N3)); fx(ws,S,f'V{e}',f'=S{e}/(S{e}+T{e})',F(num=N3))
        fx(ws,S,f'W{e}',f'=IF(Q{e}+S{e}=0,0,Q{e}/(Q{e}+S{e}))',F(num=N3)); fx(ws,S,f'X{e}',f'=IF(Q{e}=0,0,2*Q{e}/(2*Q{e}+S{e}+R{e}))',F(num=N3))
        fx(ws,S,f'Y{e}',f'=(Q{e}+T{e})/$C$10',F(num=N3,fill=BIR)); fx(ws,S,f'Z{e}',f'=U{e}-V{e}',F(num=N3))
        if i==0: ws.write_blank(f'AA{e}',None,F())
        else: fx(ws,S,f'AA{e}',f'=(V{e}-V{e-1})*(U{e}+U{e-1})/2',F(num='0.0000'))
    last=b0+3+len(rows)
    fx(ws,S,rc(b0+1,C0+7),f'=SUM(AA{b0+4}:AA{last})',F(True,N3))
# --- blok macro (gaya kelas)
b0=79
judul(ws,b0,C0,C0+8,'Rata-rata macro tiap threshold (TPR dan FPR tiga kategori dirata-rata)')
ws.write(b0+1,C0,'AUC macro trapesium',F(True)); fx(ws,S,rc(b0+1,C0+1),f'=SUM(X{b0+4}:X{b0+14})',F(True,N3))
ws.write(b0+1,C0+2,'AUC macro lengkap',F(True)); fx(ws,S,rc(b0+1,C0+3),'=AVERAGE(T30:T32)',F(True,N3))
for j,h in enumerate(['Threshold','TPR ke-1','TPR ke-2','TPR ke-3','TPR macro','FPR macro','Specificity macro','','Luas trapesium']):
    if h: ws.write(b0+2,C0+j,h,F(True))
for i in range(11):
    r=b0+3+i; e=r+1; src=[blok_start[a]+4+i for a in range(3)]
    fx(ws,S,f'P{e}',f'=P{src[0]}',F(num='0.0',fill=KUN) if 0<i<10 else F())
    for a in range(3): fx(ws,S,rc(r,C0+1+a),f'=U{src[a]}',F(num=N3))
    fx(ws,S,f'T{e}',f'=AVERAGE(Q{e}:S{e})',F(num=N3)); fx(ws,S,f'U{e}',f'=AVERAGE(V{src[0]},V{src[1]},V{src[2]})',F(num=N3)); fx(ws,S,f'V{e}',f'=1-U{e}',F(num=N3))
    if i==0: ws.write_blank(f'X{e}',None,F())
    else: fx(ws,S,f'X{e}',f'=(U{e}-U{e-1})*(T{e}+T{e-1})/2',F(num='0.0000'))
ws.set_column('P:P',30); ws.set_column('Q:AA',11.5)
# diagonal
ws.write('AC97','FPR',F(True)); ws.write('AD97','TPR',F(True)); ws.write('AC98',0,F()); ws.write('AD98',0,F()); ws.write('AC99',1,F()); ws.write('AD99',1,F())
ch=wb.add_chart({'type':'scatter','subtype':'straight_with_markers'})
for a in range(3):
    b0=blok_start[a]; r1=b0+4; r2=b0+14
    ch.add_series({'name':['Evaluasi',6+a,2],'categories':f"='Evaluasi'!$V${r1}:$V${r2}",'values':f"='Evaluasi'!$U${r1}:$U${r2}",'marker':{'type':'circle','size':5}})
ch.add_series({'name':'Macro','categories':"='Evaluasi'!$U$83:$U$93",'values':"='Evaluasi'!$T$83:$T$93",'line':{'width':2.25,'color':'#222222'},'marker':{'type':'square','size':5}})
ch.add_series({'name':'Acak','categories':"='Evaluasi'!$AC$98:$AC$99",'values':"='Evaluasi'!$AD$98:$AD$99",'line':{'dash_type':'dash','color':'#888888'},'marker':{'type':'none'}})
ch.set_title({'name':'Kurva ROC per kategori (threshold 0,1 sampai 0,9)','name_font':{'name':FONT,'size':12}})
ch.set_x_axis({'name':'FPR','min':0,'max':1,'major_gridlines':{'visible':True,'line':{'color':'#e0e0e0'}},'num_font':{'name':FONT},'name_font':{'name':FONT}})
ch.set_y_axis({'name':'TPR','min':0,'max':1,'num_font':{'name':FONT},'name_font':{'name':FONT}})
ch.set_legend({'position':'bottom','font':{'name':FONT}}); ch.set_size({'width':520,'height':420})
ws.insert_chart('AC35',ch)
textbox(ws,1,28,"""Cara pakai
1. Di SPSS, jalankan model (NOMREG atau PLUM) dengan Save, centang Estimated response probabilities dan Predicted category.
2. Isi kode dan nama kategori di C4 sampai C9, urut sama dengan EST1, EST2, EST3.
3. Hapus isi contoh di B14:E2013, lalu tempel kolom Y, EST1_1, EST2_1, EST3_1 dari Data View SPSS ke B14.
4. Kolom F sampai N dan semua tabel di kanan langsung terisi. Kapasitas 2000 baris.

Isi tabel
- Confusion matrix: COUNTIFS(Y ke-, a, Prediksi ke-, b). Prediksi = kategori dengan peluang terbesar, sama dengan PRE_1 SPSS.
- Metrik per kategori: TP diagonal, FN sisa baris, FP sisa kolom, TN = n − TP − FN − FP.
- Macro = rata-rata biasa, Weighted = dibobot n aktual.
- AUC lengkap: (R1 − n1(n1+1)/2)/(n1·n0), R1 jumlah peringkat skor kelas positif. Angkanya sama dengan SPSS ROC Curve.
- Blok threshold: positif kalau p > threshold (sama dengan file latihan kelas). Kolom TP pakai COUNTIFS dengan INDEX(EST, 0, k), jadi satu rumus dipakai tiga blok, cukup ganti k.
- Blok macro: TPR dan FPR tiga kategori dirata-rata per threshold, jadi satu kurva ROC gabungan.
- AUC trapesium: jumlah (FPR_i − FPR_i−1)(TPR_i + TPR_i−1)/2 dari titik (0,0), threshold 0,9 sampai 0,1, sampai (1,1).

Contoh yang terisi: data pengiriman (Lambat, Normal, Cepat), model ordinal.""",width=520)

# ================= Prediksi Multinom =================
S='Prediksi Multinom'; ws=wb.add_worksheet(S); ws.set_default_row(15.75)
mn=H['mn']; A=mn['res']['akhir']['tab']
judul(ws,1,1,3,'Parameter')
for j,h in enumerate(['Parameter','Nilai','Sumber']): ws.write(2,1+j,h,F(True))
for i,(a,b) in enumerate([('Kategori logit 1','Kereta'),('Kategori logit 2','Kapal'),('Kategori referensi','Truk')]):
    ws.write(3+i,1,a,F()); ws.write(3+i,2,b,F(fill=HIJ)); ws.write(3+i,3,'input di sini',F(align='left'))
judul(ws,7,1,8,'Koefisien (Parameter Estimates SPSS) dan nilai X observasi')
for j,h in enumerate(['Suku','B logit 1','B logit 2','Exp(B) logit 1','Exp(B) logit 2','Nilai X','B1 × X','B2 × X']): ws.write(8,1+j,h,F(True))
lab=['Intercept','X1 Jarak (km)','[X2=0] Mudah Rusak','[X2=1] Curah','[X3=0] Mendesak','','','']
key=['Intercept','X1','X2=0','X2=1','X3=0']
xv=[1,500,0,1,1,None,None,None]
for i in range(8):
    r=9+i; e=r+1
    ws.write(r,1,lab[i],F())
    if i<5:
        ws.write_number(r,2,round([x for x in A['Kereta'] if x['v']==key[i]][0]['B'],6),F(num='0.000000',fill=ORA))
        ws.write_number(r,3,round([x for x in A['Kapal'] if x['v']==key[i]][0]['B'],6),F(num='0.000000',fill=ORA))
        ws.write_number(r,6,xv[i],F(fill=HIJ))
    else:
        ws.write_blank(r,2,None,F(num='0.000000',fill=ORA)); ws.write_blank(r,3,None,F(num='0.000000',fill=ORA)); ws.write_blank(r,6,None,F(fill=HIJ))
    if i==0: ws.write(r,4,'-',F()); ws.write(r,5,'-',F())
    else:
        fx(ws,S,f'E{e}',f'=IF(C{e}="","",EXP(C{e}))',F(num=N3)); fx(ws,S,f'F{e}',f'=IF(D{e}="","",EXP(D{e}))',F(num=N3))
    fx(ws,S,f'H{e}',f'=C{e}*G{e}',F(num='0.000000',fill=ORA)); fx(ws,S,f'I{e}',f'=D{e}*G{e}',F(num='0.000000',fill=ORA))
ws.write('B18','η (jumlah)',F(True))
for c in 'CDEFG': ws.write_blank(f'{c}18',None,F())
fx(ws,S,'H18','=SUM(H10:H17)',F(True,'0.000000',ORA)); fx(ws,S,'I18','=SUM(I10:I17)',F(True,'0.000000',ORA))
judul(ws,19,1,3,'Peluang tiap kategori')
for j,h in enumerate(['Besaran','Nilai','Rumus']): ws.write(20,1+j,h,F(True))
pr=[('exp(η1)','=EXP(H18)','e pangkat η1'),('exp(η2)','=EXP(I18)','e pangkat η2'),('Penyebut','=1+C22+C23','1 + exp(η1) + exp(η2)'),
    ('','=C22/C24','exp(η1) / penyebut'),('','=C23/C24','exp(η2) / penyebut'),('','=1/C24','1 / penyebut'),('Total peluang','=SUM(C25:C27)','harus 1')]
for i,(a,f,t) in enumerate(pr):
    r=21+i; e=r+1
    if a=='' : fx(ws,S,f'B{e}',f'="P("&C{4+i-3}&")"',F())
    else: ws.write(r,1,a,F())
    fx(ws,S,f'C{e}',f,F(num='0.0000')); ws.write(r,3,t,F(align='left'))
ws.write('B29','Prediksi',F(True)); fx(ws,S,'C29','=INDEX(C4:C6,MATCH(MAX(C25:C27),C25:C27,0))',F(True)); ws.write('D29','peluang terbesar',F(align='left'))
ws.set_column('B:B',22); ws.set_column('C:I',13); ws.set_column('D:D',13)
textbox(ws,1,10,"""Cara pakai
1. Salin kolom B dari tabel Parameter Estimates SPSS. Blok atas (logit 1) ke kolom C, blok bawah (logit 2) ke kolom D. Baris referensi yang B-nya 0 tidak perlu ditulis.
2. Nilai X: intercept selalu 1. Prediktor numerik diisi angkanya. Dummy diisi 1 kalau observasi ada di kategori itu, 0 kalau tidak. Observasi di kategori referensi prediktor diisi 0 di semua dummy.
3. η = jumlah B × X. Peluang kategori non-referensi = exp(η) / (1 + Σexp(η)), referensi = 1 / (1 + Σexp(η)).
4. Prediksi = kategori dengan peluang terbesar. Hasilnya sama dengan kolom EST dan PRE yang disimpan SPSS.

Contoh yang terisi: model akhir data moda, observasi baru jarak 500 km, barang Curah, urgensi Mendesak.
Exp(B) dibaca: odds kategori logit dibanding referensi berubah Exp(B) kali untuk kenaikan 1 satuan X (atau dibanding kategori referensi prediktor)."""
,width=500)

# ================= Prediksi Ordinal =================
S='Prediksi Ordinal'; ws=wb.add_worksheet(S); ws.set_default_row(15.75)
po=O['par']
judul(ws,1,1,3,'Parameter')
for j,h in enumerate(['Parameter','Nilai','Sumber']): ws.write(2,1+j,h,F(True))
pp=[('θ1 (batas kategori 1 | 2)',round(po[0]['B'],6),'Threshold [Y = 1] SPSS'),('θ2 (batas kategori 2 | 3)',round(po[1]['B'],6),'Threshold [Y = 2] SPSS'),
    ('Nama kategori 1','Lambat','input'),('Nama kategori 2','Normal','input'),('Nama kategori 3','Cepat','input')]
for i,(a,b,c) in enumerate(pp):
    ws.write(3+i,1,a,F());
    if isinstance(b,float): ws.write_number(3+i,2,b,F(num='0.000000',fill=ORA))
    else: ws.write(3+i,2,b,F(fill=HIJ))
    ws.write(3+i,3,c,F(align='left'))
judul(ws,9,1,5,'Koefisien Location (SPSS) dan nilai X observasi')
for j,h in enumerate(['Suku','B','Exp(B)','Nilai X','B × X']): ws.write(10,1+j,h,F(True))
lab=['X1','X2','[X3=0] Reguler','','','']; xv=[60,5,0]
for i in range(6):
    r=11+i; e=r+1; ws.write(r,1,lab[i],F())
    if i<3: ws.write_number(r,2,round(po[2+i]['B'],6),F(num='0.000000',fill=ORA)); ws.write_number(r,4,xv[i],F(fill=HIJ))
    else: ws.write_blank(r,2,None,F(num='0.000000',fill=ORA)); ws.write_blank(r,4,None,F(fill=HIJ))
    fx(ws,S,f'D{e}',f'=IF(C{e}="","",EXP(C{e}))',F(num=N3)); fx(ws,S,f'F{e}',f'=C{e}*E{e}',F(num='0.000000',fill=ORA))
ws.write('B18','η = Σ B × X',F(True)); 
for c in 'CDE': ws.write_blank(f'{c}18',None,F())
fx(ws,S,'F18','=SUM(F12:F17)',F(True,'0.000000',ORA))
judul(ws,19,1,3,'Peluang kumulatif dan peluang kategori')
for j,h in enumerate(['Besaran','Nilai','Rumus']): ws.write(20,1+j,h,F(True))
pr=[('Logit kumulatif 1','=C4-F18','θ1 − η'),('Logit kumulatif 2','=C5-F18','θ2 − η'),('P(Y ≤ 1)','=1/(1+EXP(-C22))','1 / (1 + e^−(θ1 − η))'),
    ('P(Y ≤ 2)','=1/(1+EXP(-C23))','1 / (1 + e^−(θ2 − η))'),('P1','=C24','P(Y ≤ 1)'),('P2','=C25-C24','P(Y ≤ 2) − P(Y ≤ 1)'),('P3','=1-C25','1 − P(Y ≤ 2)')]
for i,(a,f,t) in enumerate(pr):
    r=21+i; e=r+1
    if a in('P1','P2','P3'): fx(ws,S,f'B{e}',f'="P("&C{6+int(a[1])-1}&")"',F())
    else: ws.write(r,1,a,F())
    fx(ws,S,f'C{e}',f,F(num='0.0000')); ws.write(r,3,t,F(align='left'))
ws.write('B29','Prediksi',F(True)); fx(ws,S,'C29','=INDEX(C6:C8,MATCH(MAX(C26:C28),C26:C28,0))',F(True)); ws.write('D29','peluang terbesar',F(align='left'))
ws.set_column('B:B',24); ws.set_column('C:F',13)
textbox(ws,1,7,"""Cara pakai
1. θ1 dan θ2 diambil dari baris Threshold di tabel Parameter Estimates PLUM, B prediktor dari baris Location.
2. Faktor (prediktor kategorik) di PLUM pakai referensi kategori terakhir. Dummy diisi 1 kalau observasi ada di kategori itu.
3. Model SPSS: logit P(Y ≤ j) = θj − η, dengan η = ΣB·X. Tanda minus di depan η penting. B positif berarti observasi cenderung ke kategori yang lebih tinggi.
4. Peluang kategori = selisih peluang kumulatif. Kategori 1 = P(Y ≤ 1), kategori terakhir = 1 − P(Y ≤ 2).
5. Exp(B) = odds berada di kategori yang lebih tinggi untuk kenaikan 1 satuan X, sama untuk semua batas.

Contoh yang terisi: data pengiriman, observasi baru X1 = 60, X2 = 5, layanan Express (dummy Reguler 0).""",width=500)

# ================= Biner =================
S='Biner'; ws=wb.add_worksheet(S); ws.set_default_row(15.75)
judul(ws,1,1,3,'Parameter')
for j,h in enumerate(['Parameter','Nilai','Sumber']): ws.write(2,1+j,h,F(True))
for i,(a,b) in enumerate([('TP',36),('FN',34),('FP',16),('TN',114)]):
    ws.write(3+i,1,a,F()); ws.write(3+i,2,b,F(fill=HIJ)); ws.write(3+i,3,'Classification Table SPSS',F(align='left'))
ws.write('B8','n',F()); fx(ws,S,'C8','=SUM(C4:C7)',F(fill=BIR)); ws.write('D8','dihitung',F(align='left'))
judul(ws,9,1,3,'Metrik')
for j,h in enumerate(['Metrik','Nilai','Rumus']): ws.write(10,1+j,h,F(True))
mt=[('Accuracy','=(C4+C7)/C8','(TP + TN)/n'),('Error rate','=1-C12','1 − accuracy'),('Recall (TPR)','=C4/(C4+C5)','TP/(TP + FN)'),('Specificity','=C7/(C7+C6)','TN/(TN + FP)'),
    ('Precision','=C4/(C4+C6)','TP/(TP + FP)'),('FPR','=1-C15','1 − specificity'),('F1','=2*C16*C14/(C16+C14)','2PR/(P + R)'),('Balanced accuracy','=(C14+C15)/2','(recall + spec)/2'),
    ('AUC satu titik','=(1+C14-C17)/2','(1 + TPR − FPR)/2'),('Youden J','=C14-C17','TPR − FPR')]
for i,(a,f,t) in enumerate(mt):
    r=11+i; ws.write(r,1,a,F()); fx(ws,S,rc(r,2),f,F(num=N3,fill=BIR if 'C8' in f else None)); ws.write(r,3,t,F(align='left'))
ws.set_column('B:B',20); ws.set_column('C:C',11); ws.set_column('D:D',26)
textbox(ws,1,5,"""Cara pakai
1. Classification Table SPSS biner urut kode 0 dulu: kiri atas TN, kanan atas FP, kiri bawah FN, kanan bawah TP.
2. Isi TP, FN, FP, TN di C4 sampai C7.
3. Untuk threshold lain, ganti Classification cutoff di Options Binary Logistic, lalu salin lagi empat angkanya.

Contoh yang terisi: data churn, cut 0,5.""",width=440)
wb.close()
