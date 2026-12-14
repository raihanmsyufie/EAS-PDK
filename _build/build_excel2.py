import xlsxwriter, json, sys, os
from xlsxwriter.utility import xl_rowcol_to_cell as rc, xl_col_to_name as cn
H=json.load(open('hasil.json')); H2=json.load(open('hasil2.json'))
VAL=json.load(open('nilai_cache2.json')) if os.path.exists('nilai_cache2.json') else {}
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


O=H['or']
CN=lambda c: cn(c)
def eval_sheet(K):
    D=H2[f'K{K}']; S=f'K{K}'; ws=wb.add_worksheet(S); ws.set_default_row(15.75)
    rk=lambda r,c,ab=False: rc(r,c,ab,ab)
    # ---- Parameter
    judul(ws,1,1,3,'Parameter')
    for j,h in enumerate(['Parameter','Nilai','Keterangan']): ws.write(2,1+j,h,F(True))
    for i in range(K):
        ws.write(3+i,1,f'Kode kategori ke-{i+1}',F()); ws.write(3+i,2,D['kode'][i],F(fill=HIJ)); ws.write(3+i,3,f'kode Y untuk EST{i+1}',F(align='left'))
        ws.write(3+K+i,1,f'Nama kategori ke-{i+1}',F()); ws.write(3+K+i,2,D['nama'][i],F(fill=HIJ)); ws.write(3+K+i,3,'label',F(align='left'))
    nrow=3+2*K   # 0-based
    R0=nrow+4; R1=R0+1999
    e0,e1=R0+1,R1+1
    KOD=f'$C$4:$C${3+K}'; NAM=f'$C${4+K}:$C${3+2*K}'; NREF=f'$C${nrow+1}'
    ws.write(nrow,1,'n (banyak data)',F()); fx(ws,S,rc(nrow,2),f'=COUNT(B{e0}:B{e1})',F(fill=BIR)); ws.write(nrow,3,'dihitung',F(align='left'))
    note(ws,'C4',f'Kode ke-1 sampai ke-{K} urut sama dengan kolom EST1 sampai EST{K}. Dipakai di kolom Y ke-.')
    # ---- Data
    cY=1; cE=2; cYk=2+K; cPk=3+K; cPr=4+K; cB=5+K; cP=6+K; cL=7+K; cR=8+K; cLast=7+2*K
    L=lambda c: cn(c)
    rng=lambda c: f'${L(c)}${e0}:${L(c)}${e1}'
    ESTR=f'${L(cE)}${e0}:${L(cE+K-1)}${e1}'
    judul(ws,R0-2,1,cLast,f'Data (tempel Y dan EST1 sampai EST{K} dari SPSS ke kolom B sampai {L(cE+K-1)}, kolom lain terisi sendiri)')
    hd=['Y (kode)']+[f'EST{k+1}' for k in range(K)]+['Y ke-','Prediksi ke-','Prediksi','Benar','p aktual','−ln p']+[f'Peringkat {k+1}' for k in range(K)]
    for j,h in enumerate(hd): ws.write(R0-1,1+j,h,F(True))
    y=D['y']; P=D['P']
    for i in range(2000):
        r=R0+i; e=r+1; ada=i<len(y)
        if ada: ws.write_number(r,cY,D['kode'][y[i]],F())
        else: ws.write_blank(r,cY,None,F())
        for k in range(K):
            if ada: ws.write_number(r,cE+k,round(P[i][k],6),F(num='0.000000'))
            else: ws.write_blank(r,cE+k,None,F(num='0.000000'))
        E1,EK=L(cE),L(cE+K-1)
        fs=[(cYk,f'=IF(B{e}="","",MATCH(B{e},{KOD},0))',F(fill=HIJ)),
            (cPk,f'=IF(B{e}="","",MATCH(MAX({E1}{e}:{EK}{e}),{E1}{e}:{EK}{e},0))',F()),
            (cPr,f'=IF(B{e}="","",INDEX({NAM},{L(cPk)}{e}))',F()),
            (cB,f'=IF(B{e}="","",IF({L(cYk)}{e}={L(cPk)}{e},1,0))',F()),
            (cP,f'=IF(B{e}="","",INDEX({E1}{e}:{EK}{e},{L(cYk)}{e}))',F(num='0.000000')),
            (cL,f'=IF(B{e}="","",-LN({L(cP)}{e}))',F(num='0.0000'))]
        for k in range(K):
            ce=L(cE+k); fs.append((cR+k,f'=IF(B{e}="","",RANK.AVG({ce}{e},{ce}${e0}:{ce}${e1},1))',F(num='0.0')))
        for c,f,fmt in fs:
            if ada: fx(ws,S,rc(r,c),f,fmt)
            else: ws.write_formula(r,c,f,fmt,'')
    ws.set_column(1,1,10); ws.set_column(cE,cE+K-1,10); ws.set_column(cYk,cPk,11); ws.set_column(cPr,cPr,13); ws.set_column(cB,cB,7); ws.set_column(cP,cL,9); ws.set_column(cR,cLast,11)
    # ---- Confusion
    C0=cLast+2; A=lambda c: L(C0+c)
    judul(ws,1,C0,C0+K+1,'Confusion matrix (baris aktual, kolom prediksi)')
    ws.write(2,C0,'Aktual \\ Prediksi',F(True))
    for k in range(K): fx(ws,S,rc(2,C0+1+k),f'=C{4+K+k}',F(True))
    ws.write(2,C0+K+1,'Total',F(True))
    for a in range(K):
        r=3+a; fx(ws,S,rc(r,C0),f'=C{4+K+a}',F(True))
        for b in range(K): fx(ws,S,rc(r,C0+1+b),f'=COUNTIFS({rng(cYk)},{a+1},{rng(cPk)},{b+1})',F(fill=HIJ if a==b else None))
        fx(ws,S,rc(r,C0+K+1),f'=SUM({rc(r,C0+1)}:{rc(r,C0+K)})',F())
    ws.write(3+K,C0,'Total',F(True))
    for b in range(K+1): fx(ws,S,rc(3+K,C0+1+b),f'=SUM({rc(3,C0+1+b)}:{rc(2+K,C0+1+b)})',F(True))
    # ---- Metrik
    m0=5+K
    judul(ws,m0,C0,C0+11,'Metrik per kategori (one-vs-rest)')
    for j,h in enumerate(['Kategori','n aktual','TP','FN','FP','TN','Recall','Specificity','Precision','F1','Balanced','Interpretasi otomatis']): ws.write(m0+1,C0+j,h,F(True))
    rows=list(range(m0+2,m0+2+K)); e_=[r+1 for r in rows]
    for a,r in enumerate(rows):
        e=r+1
        fx(ws,S,f'{A(0)}{e}',f'=C{4+K+a}',F(True)); fx(ws,S,f'{A(1)}{e}',f'={rc(3+a,C0+K+1)}',F(fill=BIR))
        fx(ws,S,f'{A(2)}{e}',f'={rc(3+a,C0+1+a)}',F()); fx(ws,S,f'{A(3)}{e}',f'={A(1)}{e}-{A(2)}{e}',F())
        fx(ws,S,f'{A(4)}{e}',f'={rc(3+K,C0+1+a)}-{A(2)}{e}',F()); fx(ws,S,f'{A(5)}{e}',f'={NREF}-{A(2)}{e}-{A(3)}{e}-{A(4)}{e}',F(fill=BIR))
        fx(ws,S,f'{A(6)}{e}',f'={A(2)}{e}/({A(2)}{e}+{A(3)}{e})',F(num=N3)); fx(ws,S,f'{A(7)}{e}',f'={A(5)}{e}/({A(5)}{e}+{A(4)}{e})',F(num=N3))
        fx(ws,S,f'{A(8)}{e}',f'=IF({A(2)}{e}+{A(4)}{e}=0,0,{A(2)}{e}/({A(2)}{e}+{A(4)}{e}))',F(num=N3)); fx(ws,S,f'{A(9)}{e}',f'=IF({A(2)}{e}=0,0,2*{A(2)}{e}/(2*{A(2)}{e}+{A(4)}{e}+{A(3)}{e}))',F(num=N3))
        fx(ws,S,f'{A(10)}{e}',f'=({A(6)}{e}+{A(7)}{e})/2',F(num=N3))
        fx(ws,S,f'{A(11)}{e}',f'={A(0)}{e}&": recall "&FIXED({A(6)}{e},3)&" ("&{A(2)}{e}&" dari "&{A(1)}{e}&" tertangkap), precision "&FIXED({A(8)}{e},3)&" ("&{A(2)}{e}&" dari "&({A(2)}{e}+{A(4)}{e})&" prediksi benar), F1 "&FIXED({A(9)}{e},3)&"."&IF({A(2)}{e}=0," Kategori ini tidak pernah tertebak.",IF({A(6)}{e}<0.5," Lebih banyak yang terlewat daripada yang tertangkap.",""))&IF(AND({A(2)}{e}>0,{A(8)}{e}<0.5)," Lebih dari setengah prediksi kategori ini salah.","")',F(align='left'))
    rM=m0+2+K; rW=rM+1; eM=rM+1; eW=rW+1; ea,eb=e_[0],e_[-1]
    ws.write(rM,C0,'Macro',F(True)); ws.write(rW,C0,'Weighted',F(True))
    for j in range(6,11):
        c=A(j); fx(ws,S,f'{c}{eM}',f'=AVERAGE({c}{ea}:{c}{eb})',F(True,N3)); fx(ws,S,f'{c}{eW}',f'=SUMPRODUCT(${A(1)}${ea}:${A(1)}${eb},{c}{ea}:{c}{eb})/{NREF}',F(True,N3,BIR))
    for j in range(1,6): ws.write_blank(rM,C0+j,None,F()); ws.write_blank(rW,C0+j,None,F())
    F1R=f'{A(9)}{ea}:{A(9)}{eb}'; CATR=f'{A(0)}{ea}:{A(0)}{eb}'
    fx(ws,S,f'{A(11)}{eM}',f'="Macro F1 "&FIXED({A(9)}{eM},3)&", weighted F1 "&FIXED({A(9)}{eW},3)&IF({A(9)}{eW}-{A(9)}{eM}>0.05,". Weighted lebih tinggi, kinerja ditopang kategori yang datanya banyak.",IF({A(9)}{eM}-{A(9)}{eW}>0.05,". Macro lebih tinggi, kategori yang datanya sedikit justru lebih mudah ditebak.",". Keduanya hampir sama, kinerja relatif merata antarkategori."))',F(align='left'))
    fx(ws,S,f'{A(11)}{eW}',f'="Paling mudah dikenali "&INDEX({CATR},MATCH(MAX({F1R}),{F1R},0))&" (F1 "&FIXED(MAX({F1R}),3)&"), paling sulit "&INDEX({CATR},MATCH(MIN({F1R}),{F1R},0))&" (F1 "&FIXED(MIN({F1R}),3)&")."',F(align='left'))
    # ---- Ringkasan
    s0=10+2*K
    judul(ws,s0,C0,C0+2,'Ringkasan model')
    NR=f'{A(1)}{ea}:{A(1)}{eb}'
    rr=[('Accuracy',f'=SUM({rng(cB)})/{NREF}'),('Error rate',f'=1-{A(1)}{s0+2}'),('Micro F1',f'=SUM({A(2)}{ea}:{A(2)}{eb})/(SUM({A(2)}{ea}:{A(2)}{eb})+SUM({A(4)}{ea}:{A(4)}{eb}))'),
        ('Macro recall',f'={A(6)}{eM}'),('Macro F1',f'={A(9)}{eM}'),('Weighted F1',f'={A(9)}{eW}'),('Baseline (tebak kelas terbanyak)',f'=MAX({NR})/{NREF}'),
        ('Log loss',f'=AVERAGE({rng(cL)})'),('Log loss baseline',f'=-SUMPRODUCT({NR}/{NREF},LN({NR}/{NREF}))')]
    ref={}
    for i,(lab,f) in enumerate(rr):
        r=s0+1+i; ref[lab]=f'{A(1)}{r+1}'; ws.write(r,C0,lab,F(align='left')); fx(ws,S,rc(r,C0+1),f,F(num=N3,fill=BIR if NREF in f else None))
    acc,base,ll,llb=ref['Accuracy'],ref['Baseline (tebak kelas terbanyak)'],ref['Log loss'],ref['Log loss baseline']
    kal=[f'=FIXED({acc}*100,1)&"% observasi ("&SUM({rng(cB)})&" dari "&{NREF}&") diklasifikasikan benar."',
         f'="Sisanya "&FIXED({ref["Error rate"]}*100,1)&"% salah klasifikasi."',
         '="Pada klasifikasi satu label, micro F1 sama dengan accuracy."',
         f'="Rata-rata per kategori, model menangkap "&FIXED({ref["Macro recall"]}*100,1)&"% observasi kategori itu."',
         f'={A(11)}{eM}', f'={A(11)}{eW}',
         f'=IF({acc}>{base},"Accuracy "&FIXED(({acc}-{base})*100,1)&" poin % di atas baseline "&FIXED({base}*100,1)&"%, jadi model lebih baik daripada selalu menebak kategori terbanyak.","Accuracy tidak melampaui baseline "&FIXED({base}*100,1)&"%, model belum lebih baik daripada selalu menebak kategori terbanyak.")&" Rasio kategori terbesar dan terkecil "&FIXED(MAX({NR})/MIN({NR}),2)&" : 1"&IF(MAX({NR})/MIN({NR})>=3,", data timpang, jadi baca macro recall dan F1, bukan accuracy saja.",", data relatif seimbang.")',
         f'=IF({ll}<{llb},"Log loss "&FIXED({ll},3)&" lebih kecil dari baseline "&FIXED({llb},3)&", peluang dari model lebih informatif daripada proporsi kelas.","Log loss "&FIXED({ll},3)&" tidak lebih kecil dari baseline "&FIXED({llb},3)&", peluang dari model belum informatif.")',
         '="Baseline = log loss kalau tiap observasi diberi peluang sebesar proporsi kelasnya."']
    for i,f in enumerate(kal): fx(ws,S,rc(s0+1+i,C0+2),f,F(align='left'))
    # ---- AUC lengkap
    u0=21+2*K
    judul(ws,u0,C0,C0+6,'AUC lengkap per kategori (metode peringkat, sama dengan SPSS ROC Curve)')
    for j,h in enumerate(['Kategori','n1 positif','n0 negatif','R1 jumlah peringkat','AUC','Kategori AUC','Interpretasi otomatis']): ws.write(u0+1,C0+j,h,F(True))
    lab_auc=lambda c: f'IF({c}>=0.9,"Sangat baik",IF({c}>=0.8,"Baik",IF({c}>=0.7,"Cukup",IF({c}>=0.6,"Lemah","Acak"))))'
    for a in range(K):
        r=u0+2+a; e=r+1
        fx(ws,S,f'{A(0)}{e}',f'=C{4+K+a}',F(True)); fx(ws,S,f'{A(1)}{e}',f'={A(1)}{e_[a]}',F(fill=BIR)); fx(ws,S,f'{A(2)}{e}',f'={NREF}-{A(1)}{e}',F(fill=BIR))
        fx(ws,S,f'{A(3)}{e}',f'=SUMIFS({rng(cR+a)},{rng(cYk)},{a+1})',F(num='0.0'))
        fx(ws,S,f'{A(4)}{e}',f'=({A(3)}{e}-{A(1)}{e}*({A(1)}{e}+1)/2)/({A(1)}{e}*{A(2)}{e})',F(num=N3))
        fx(ws,S,f'{A(5)}{e}',f'={lab_auc(A(4)+str(e))}',F())
        fx(ws,S,f'{A(6)}{e}',f'={A(0)}{e}&": AUC "&FIXED({A(4)}{e},3)&" ("&LOWER({A(5)}{e})&"). Untuk satu observasi "&{A(0)}{e}&" dan satu observasi kategori lain yang diambil acak, peluang model memberi skor "&{A(0)}{e}&" lebih tinggi ke observasi yang benar "&FIXED({A(4)}{e}*100,1)&"%."',F(align='left'))
    r=u0+2+K; e=r+1; ua,ub=u0+3,u0+2+K
    ws.write(r,C0,'Macro',F(True)); 
    for j in (1,2,3): ws.write_blank(r,C0+j,None,F())
    fx(ws,S,f'{A(4)}{e}',f'=AVERAGE({A(4)}{ua}:{A(4)}{ub})',F(True,N3)); fx(ws,S,f'{A(5)}{e}',f'={lab_auc(A(4)+str(e))}',F(True))
    fx(ws,S,f'{A(6)}{e}',f'="Rata-rata AUC "&FIXED({A(4)}{e},3)&". Paling mudah dipisahkan "&INDEX({A(0)}{ua}:{A(0)}{ub},MATCH(MAX({A(4)}{ua}:{A(4)}{ub}),{A(4)}{ua}:{A(4)}{ub},0))&", paling sulit "&INDEX({A(0)}{ua}:{A(0)}{ub},MATCH(MIN({A(4)}{ua}:{A(4)}{ub}),{A(4)}{ua}:{A(4)}{ub},0))&"."',F(align='left'))
    # ---- Threshold blocks
    ths=[0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0.1]; bstart=[]
    for a in range(K):
        b0=25+3*K+15*a; bstart.append(b0)
        judul(ws,b0,C0,C0+11,'',formula=f'="Threshold 0,1 sampai 0,9 · positif = "&C{4+K+a}&", negatif = kategori lain"',sh=S)
        ws.write(b0+1,C0,'Kategori ke-',F()); ws.write(b0+1,C0+1,a+1,F(fill=HIJ)); ws.write(b0+1,C0+2,'n positif',F()); fx(ws,S,rc(b0+1,C0+3),f'={A(1)}{e_[a]}',F(fill=BIR))
        ws.write(b0+1,C0+4,'n negatif',F()); fx(ws,S,rc(b0+1,C0+5),f'={NREF}-{rc(b0+1,C0+3)}',F(fill=BIR))
        ws.write(b0+1,C0+6,'AUC trapesium',F(True)); ws.write(b0+1,C0+8,'Threshold J maks',F(True))
        for j,h in enumerate(['Threshold','TP','FN','FP','TN','TPR (recall)','FPR','Precision','F1','Accuracy','Youden J','Luas trapesium']): ws.write(b0+2,C0+j,h,F(True))
        k=rc(b0+1,C0+1,True,True); npos=rc(b0+1,C0+3,True,True); nneg=rc(b0+1,C0+5,True,True)
        for i,t in enumerate(['start']+ths+['end']):
            r=b0+3+i; e=r+1
            if t=='start':
                ws.write(r,C0,'titik (0,0)',F()); ws.write(r,C0+1,0,F()); fx(ws,S,rc(r,C0+2),f'={npos}',F()); ws.write(r,C0+3,0,F()); fx(ws,S,rc(r,C0+4),f'={nneg}',F())
            elif t=='end':
                ws.write(r,C0,'titik (1,1)',F()); fx(ws,S,rc(r,C0+1),f'={npos}',F()); ws.write(r,C0+2,0,F()); fx(ws,S,rc(r,C0+3),f'={nneg}',F()); ws.write(r,C0+4,0,F())
            else:
                ws.write_number(r,C0,t,F(num='0.0',fill=KUN))
                fx(ws,S,rc(r,C0+1),f'=COUNTIFS({rng(cYk)},{k},INDEX({ESTR},0,{k}),">"&{A(0)}{e})',F(fill=KUN))
                fx(ws,S,rc(r,C0+2),f'={npos}-{A(1)}{e}',F())
                fx(ws,S,rc(r,C0+3),f'=COUNTIFS(INDEX({ESTR},0,{k}),">"&{A(0)}{e})-{A(1)}{e}',F(fill=KUN))
                fx(ws,S,rc(r,C0+4),f'={nneg}-{A(3)}{e}',F())
            fx(ws,S,f'{A(5)}{e}',f'={A(1)}{e}/({A(1)}{e}+{A(2)}{e})',F(num=N3)); fx(ws,S,f'{A(6)}{e}',f'={A(3)}{e}/({A(3)}{e}+{A(4)}{e})',F(num=N3))
            fx(ws,S,f'{A(7)}{e}',f'=IF({A(1)}{e}+{A(3)}{e}=0,0,{A(1)}{e}/({A(1)}{e}+{A(3)}{e}))',F(num=N3)); fx(ws,S,f'{A(8)}{e}',f'=IF({A(1)}{e}=0,0,2*{A(1)}{e}/(2*{A(1)}{e}+{A(3)}{e}+{A(2)}{e}))',F(num=N3))
            fx(ws,S,f'{A(9)}{e}',f'=({A(1)}{e}+{A(4)}{e})/{NREF}',F(num=N3,fill=BIR)); fx(ws,S,f'{A(10)}{e}',f'={A(5)}{e}-{A(6)}{e}',F(num=N3))
            if i==0: ws.write_blank(f'{A(11)}{e}',None,F())
            else: fx(ws,S,f'{A(11)}{e}',f'=({A(6)}{e}-{A(6)}{e-1})*({A(5)}{e}+{A(5)}{e-1})/2',F(num='0.0000'))
        t1,t9=b0+5,b0+13   # 1-based baris threshold 0,9 dan 0,1
        aucc=rc(b0+1,C0+7); fx(ws,S,aucc,f'=SUM({A(11)}{b0+5}:{A(11)}{b0+14})',F(True,N3))
        JR=f'{A(10)}{t1}:{A(10)}{t9}'; TR=f'{A(0)}{t1}:{A(0)}{t9}'
        thrJ=rc(b0+1,C0+9); fx(ws,S,thrJ,f'=INDEX({TR},MATCH(MAX({JR}),{JR},0))',F(True,'0.0'))
        ws.merge_range(b0+14,C0,b0+14,C0+11,'',F(align='left'))
        fx(ws,S,rc(b0+14,C0),f'="Positif = "&C{4+K+a}&". Threshold turun dari 0,9 ke 0,1, TPR naik dari "&FIXED({A(5)}{t1},3)&" ke "&FIXED({A(5)}{t9},3)&" dan FPR ikut naik dari "&FIXED({A(6)}{t1},3)&" ke "&FIXED({A(6)}{t9},3)&". Youden J terbesar di threshold "&FIXED({thrJ},1)&" (TPR "&FIXED(INDEX({A(5)}{t1}:{A(5)}{t9},MATCH(MAX({JR}),{JR},0)),3)&", FPR "&FIXED(INDEX({A(6)}{t1}:{A(6)}{t9},MATCH(MAX({JR}),{JR},0)),3)&"). AUC trapesium "&FIXED({aucc},3)&"."',F(align='left'))
    # ---- Macro block
    q0=25+3*K+15*K
    judul(ws,q0,C0,C0+K+5,'Rata-rata macro tiap threshold (TPR dan FPR semua kategori dirata-rata)')
    ws.write(q0+1,C0,'AUC macro trapesium',F(True)); fx(ws,S,rc(q0+1,C0+1),f'=SUM({A(K+5)}{q0+5}:{A(K+5)}{q0+14})',F(True,N3))
    ws.write(q0+1,C0+2,'AUC macro lengkap',F(True)); fx(ws,S,rc(q0+1,C0+3),f'={A(4)}{u0+3+K}',F(True,N3))
    hh=['Threshold']+[f'TPR ke-{k+1}' for k in range(K)]+['TPR macro','FPR macro','Specificity macro','','Luas trapesium']
    for j,h in enumerate(hh):
        if h: ws.write(q0+2,C0+j,h,F(True))
    for i in range(11):
        r=q0+3+i; e=r+1; src=[bstart[a]+4+i for a in range(K)]
        fx(ws,S,f'{A(0)}{e}',f'={A(0)}{src[0]}',F(num='0.0',fill=KUN) if 0<i<10 else F())
        for a in range(K): fx(ws,S,rc(r,C0+1+a),f'={A(5)}{src[a]}',F(num=N3))
        fx(ws,S,f'{A(K+1)}{e}',f'=AVERAGE({A(1)}{e}:{A(K)}{e})',F(num=N3))
        fx(ws,S,f'{A(K+2)}{e}','=AVERAGE('+','.join(f'{A(6)}{s}' for s in src)+')',F(num=N3))
        fx(ws,S,f'{A(K+3)}{e}',f'=1-{A(K+2)}{e}',F(num=N3))
        if i==0: ws.write_blank(f'{A(K+5)}{e}',None,F())
        else: fx(ws,S,f'{A(K+5)}{e}',f'=({A(K+2)}{e}-{A(K+2)}{e-1})*({A(K+1)}{e}+{A(K+1)}{e-1})/2',F(num='0.0000'))
    ws.merge_range(q0+14,C0,q0+14,C0+11,'',F(align='left'))
    fx(ws,S,rc(q0+14,C0),f'="Kurva macro, AUC trapesium "&FIXED({rc(q0+1,C0+1)},3)&" dan rata-rata AUC lengkap "&FIXED({rc(q0+1,C0+3)},3)&". Selisih keduanya muncul karena trapesium hanya memakai 9 threshold, sedangkan AUC lengkap memakai semua skor."',F(align='left'))
    ws.set_column(C0,C0,30); ws.set_column(C0+1,C0+10,11.5); ws.set_column(C0+11,C0+11,12)
    # ---- Grafik
    dc=C0+13; dr=q0+17
    ws.write(dr,dc,'FPR',F(True)); ws.write(dr,dc+1,'TPR',F(True)); ws.write(dr+1,dc,0,F()); ws.write(dr+1,dc+1,0,F()); ws.write(dr+2,dc,1,F()); ws.write(dr+2,dc+1,1,F())
    ch=wb.add_chart({'type':'scatter','subtype':'straight_with_markers'})
    for a in range(K):
        b0=bstart[a]; r1=b0+4; r2=b0+14
        ch.add_series({'name':[S,3+K+a,2],'categories':f"='{S}'!${A(6)}${r1}:${A(6)}${r2}",'values':f"='{S}'!${A(5)}${r1}:${A(5)}${r2}",'marker':{'type':'circle','size':5}})
    ch.add_series({'name':'Macro','categories':f"='{S}'!${A(K+2)}${q0+4}:${A(K+2)}${q0+14}",'values':f"='{S}'!${A(K+1)}${q0+4}:${A(K+1)}${q0+14}",'line':{'width':2.25,'color':'#222222'},'marker':{'type':'square','size':5}})
    ch.add_series({'name':'Acak','categories':f"='{S}'!${L(dc)}${dr+2}:${L(dc)}${dr+3}",'values':f"='{S}'!${L(dc+1)}${dr+2}:${L(dc+1)}${dr+3}",'line':{'dash_type':'dash','color':'#888888'},'marker':{'type':'none'}})
    ch.set_title({'name':'Kurva ROC per kategori (threshold 0,1 sampai 0,9)','name_font':{'name':FONT,'size':12}})
    ch.set_x_axis({'name':'FPR','min':0,'max':1,'major_gridlines':{'visible':True,'line':{'color':'#e0e0e0'}},'num_font':{'name':FONT},'name_font':{'name':FONT}})
    ch.set_y_axis({'name':'TPR','min':0,'max':1,'num_font':{'name':FONT},'name_font':{'name':FONT}})
    ch.set_legend({'position':'bottom','font':{'name':FONT}}); ch.set_size({'width':560,'height':440})
    ws.insert_chart(bstart[0],dc,ch)
    extra=("\n\nK = 2: kategori ke-2 adalah kelas positif biner yang biasa (kode 1). Metrik kategori ke-1 adalah cerminannya, recall ke-1 = specificity ke-2. "
           "AUC kedua kategori sama.") if K==2 else ""
    textbox(ws,1,C0+13,f"""Cara pakai sheet K{K} (Y dengan {K} kategori)
1. SPSS: jalankan model dengan Save, centang Estimated response probabilities (biner: Probabilities).
2. Isi kode dan nama kategori di C4 sampai C{3+2*K}, urut sama dengan EST1 sampai EST{K}.
3. Hapus contoh di B{e0}:{L(cE+K-1)}{e1}, lalu tempel kolom Y dan EST dari Data View ke B{e0}. Biner: EST1 = 1 − PRE_1, EST2 = PRE_1.
4. Semua tabel di kanan terisi, termasuk kolom Interpretasi otomatis. Kalimatnya bisa langsung disalin.

Peta isi
- Confusion matrix di {A(0)}2, metrik per kategori di {A(0)}{m0+1}, ringkasan di {A(0)}{s0+1}, AUC lengkap di {A(0)}{u0+1}.
- Blok threshold mulai {A(0)}{bstart[0]+1}, satu blok per kategori. Blok macro di {A(0)}{q0+1}. Grafik ROC di {L(dc)}{bstart[0]+1}.
- Positif kalau p > threshold. Threshold (sel kuning) boleh diganti.

Contoh terisi: {D['sumber']}.{extra}""",width=540)
for K in (2,3,4,5): eval_sheet(K)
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
Sheet ini untuk soal yang hanya memberi Classification Table. Kalau ada kolom peluang, pakai sheet K2.
1. Classification Table SPSS biner urut kode 0 dulu: kiri atas TN, kanan atas FP, kiri bawah FN, kanan bawah TP.
2. Isi TP, FN, FP, TN di C4 sampai C7.
3. Untuk threshold lain, ganti Classification cutoff di Options Binary Logistic, lalu salin lagi empat angkanya.

Contoh yang terisi: data churn, cut 0,5.""",width=440)
wb.close()
