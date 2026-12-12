import pyreadstat, numpy as np, pandas as pd, json, math
from scipy import stats, optimize
from sklearn.metrics import roc_auc_score
import statsmodels.api as sm
from math import lgamma

def num_hess(f, x, h=1e-4):
    k=len(x); H=np.zeros((k,k))
    for i in range(k):
        for j in range(k):
            e1=np.zeros(k); e2=np.zeros(k); e1[i]=h; e2[j]=h
            H[i,j]=(f(x+e1+e2)-f(x+e1-e2)-f(x-e1+e2)+f(x-e1-e2))/(4*h*h)
    return H

def lmcoef(Y, groups, J):
    # sum over patterns of ln multinomial coefficient
    s=0
    df=pd.DataFrame({'g':groups,'y':Y})
    for _,g in df.groupby('g'):
        c=g.y.value_counts().values; n=c.sum()
        s+=lgamma(n+1)-sum(lgamma(x+1) for x in c)
    return s

# ---------- evaluasi umum ----------
def evaluasi(y, P, nama):
    K=len(nama); N=len(y)
    pred=P.argmax(1)
    CM=np.zeros((K,K),int)
    for a,b in zip(y,pred): CM[a,b]+=1
    per=[]
    for k in range(K):
        TP=CM[k,k]; FN=CM[k].sum()-TP; FP=CM[:,k].sum()-TP; TN=N-TP-FN-FP
        rec=TP/(TP+FN) if TP+FN else 0; spe=TN/(TN+FP) if TN+FP else 0
        pre=TP/(TP+FP) if TP+FP else 0; f1=2*TP/(2*TP+FP+FN) if TP else 0
        per.append(dict(kelas=nama[k],TP=int(TP),FN=int(FN),FP=int(FP),TN=int(TN),n=int(CM[k].sum()),rec=rec,spe=spe,pre=pre,f1=f1,bal=(rec+spe)/2))
    nk=np.array([p['n'] for p in per])
    agg={}
    for m in ['rec','spe','pre','f1']:
        v=np.array([p[m] for p in per]); agg['macro_'+m]=v.mean(); agg['w_'+m]=(nk*v).sum()/N
    acc=np.trace(CM)/N
    agg['acc']=acc; agg['err']=1-acc
    sTP=sum(p['TP'] for p in per); sFP=sum(p['FP'] for p in per); sFN=sum(p['FN'] for p in per)
    agg['micro']=sTP/(sTP+sFP)
    agg['base']=nk.max()/N
    eps=1e-15
    agg['logloss']=-np.mean(np.log(np.clip(P[np.arange(N),y],eps,1)))
    agg['logloss_base']=-np.sum((nk/N)*np.log(nk/N))
    # threshold
    ths=[round(0.1*i,1) for i in range(1,10)]
    thr=[]
    roc=[]
    for k in range(K):
        pos=(y==k); s=P[:,k]
        rows=[]
        for t in ths:
            pp=s>t
            TP=int((pp&pos).sum()); FP=int((pp&~pos).sum()); FN=int((~pp&pos).sum()); TN=int((~pp&~pos).sum())
            tpr=TP/(TP+FN); fpr=FP/(FP+TN); pre=TP/(TP+FP) if TP+FP else 0
            f1=2*TP/(2*TP+FP+FN) if TP else 0
            rows.append(dict(t=t,TP=TP,FP=FP,FN=FN,TN=TN,tpr=tpr,fpr=fpr,spe=1-fpr,pre=pre,f1=f1,acc=(TP+TN)/N,J=tpr-fpr))
        pts=[(1.0,1.0)]+[(r['fpr'],r['tpr']) for r in rows]+[(0.0,0.0)]
        pts=sorted(pts)
        auc_tr=sum((pts[i][0]-pts[i-1][0])*(pts[i][1]+pts[i-1][1])/2 for i in range(1,len(pts)))
        auc=roc_auc_score(pos.astype(int),s)
        # full ROC points (sklearn)
        from sklearn.metrics import roc_curve
        f,tp,_=roc_curve(pos.astype(int),s)
        thr.append(dict(kelas=nama[k],rows=rows,auc_tr=auc_tr,auc=auc,full=[[round(a,4),round(b,4)] for a,b in zip(f,tp)]))
    return dict(CM=CM.tolist(),per=per,agg=agg,thr=thr,pred=pred.tolist())

H={}
# ================= MULTINOMIAL MODA =================
d,meta=pyreadstat.read_sav('moda.sav')
d=d.astype({'Y_Moda':int,'X2_Jenis_Barang':int,'X3_Urgensi':int,'X4_Ukuran_Perusahaan':int})
nmY=['Kereta','Kapal','Truk']; nmX2=['Mudah Rusak','Curah','Umum']; nmX3=['Mendesak','Reguler']; nmX4=['Menengah','Besar','Kecil']
n=len(d)
M={}
M['n']=n
M['Ycount']=[int((d.Y_Moda==k).sum()) for k in range(3)]
M['X1mean']=[[float(d[d.Y_Moda==k].X1_Jarak_km.mean()),float(d[d.Y_Moda==k].X1_Jarak_km.std())] for k in range(3)]+[[float(d.X1_Jarak_km.mean()),float(d.X1_Jarak_km.std())]]
M['X1minmax']=[float(d.X1_Jarak_km.min()),float(d.X1_Jarak_km.max())]
ct={}
for v,nm in [('X2_Jenis_Barang',nmX2),('X3_Urgensi',nmX3),('X4_Ukuran_Perusahaan',nmX4)]:
    t=pd.crosstab(d[v],d.Y_Moda).values
    chi,p,dof,ex=stats.chi2_contingency(t,correction=False)
    V=math.sqrt(chi/(n*(min(t.shape)-1)))
    ct[v]=dict(tab=t.tolist(),nama=nm,chi=chi,p=p,df=dof,V=V,ex=ex.tolist(),minex=float(ex.min()))
M['ct']=ct
def design(dd, vars_):
    cols=[]; names=[]
    for v in vars_:
        if v=='X1_Jarak_km': cols.append(dd[v].values.astype(float)); names.append('X1')
        else:
            L=sorted(dd[v].unique()); 
            for c in L[:-1]: cols.append((dd[v]==c).astype(float).values); names.append(f'{v[:2]}={c}')
    X=np.column_stack([np.ones(len(dd))]+cols); return X,['Intercept']+names
yb=d.Y_Moda.map({2:0,0:1,1:2}).values  # Truk base
def fitmn(vars_):
    X,nm=design(d,vars_)
    r=sm.MNLogit(yb,X).fit(disp=0,method='newton',maxiter=200)
    return r,nm
grp=d.X1_Jarak_km.astype(str)+'_'+d.X2_Jenis_Barang.astype(str)+'_'+d.X3_Urgensi.astype(str)
grp4=grp+'_'+d.X4_Ukuran_Perusahaan.astype(str)
def m2ll(llf,g): return -2*(llf+lmcoef(d.Y_Moda.values,g,3))
nj=np.array(M['Ycount']); LL0=(nj*np.log(nj/n)).sum()
res={}
for key,vars_,g in [('awal',['X1_Jarak_km','X2_Jenis_Barang','X3_Urgensi','X4_Ukuran_Perusahaan'],grp4),('akhir',['X1_Jarak_km','X2_Jenis_Barang','X3_Urgensi'],grp)]:
    r,nm=fitmn(vars_)
    par=[]
    for j,lab in [(1,'Kereta'),(0,'Kapal')]:
        pass
    B=r.params; SE=r.bse  # columns: 0 -> y=1 (Kereta), 1 -> y=2 (Kapal)
    tab={}
    for col,lab in [(0,'Kereta'),(1,'Kapal')]:
        rows=[]
        for i,nmv in enumerate(nm):
            b=B[i,col]; se=SE[i,col]; w=(b/se)**2; p=1-stats.chi2.cdf(w,1)
            rows.append(dict(v=nmv,B=b,SE=se,W=w,p=p,OR=math.exp(b)))
        tab[lab]=rows
    G=-2*(LL0-r.llf); dfG=(X:=design(d,vars_)[0]).shape[1]*2-2
    # LR per effect
    lr=[]
    for v in vars_:
        sub=[u for u in vars_ if u!=v]
        if sub:
            Xs,_=design(d,sub); rs=sm.MNLogit(yb,Xs).fit(disp=0,method='newton',maxiter=200); lls=rs.llf
        else: lls=LL0
        chi=-2*(lls-r.llf); dfv=2*(1 if v=='X1_Jarak_km' else d[v].nunique()-1)
        lr.append(dict(v=v,chi=chi,df=dfv,p=1-stats.chi2.cdf(chi,dfv),m2ll_red=-2*(lls+lmcoef(d.Y_Moda.values,g,3))))
    cs=1-math.exp(-G/n); nag=cs/(1-math.exp(2*LL0/n)); mcf=1-r.llf/LL0
    res[key]=dict(tab=tab,G=G,dfG=dfG,pG=1-stats.chi2.cdf(G,dfG),lr=lr,m2ll0=m2ll(LL0,g),m2ll1=m2ll(r.llf,g),aic1=-2*r.llf+2*dfG+4,
                  cs=cs,nag=nag,mcf=mcf,nm=nm,chikrit=stats.chi2.ppf(.95,dfG))
    if key=='akhir':
        P=r.predict(design(d,vars_)[0])  # cols: Truk, Kereta, Kapal
        Pm=np.column_stack([P[:,1],P[:,2],P[:,0]])
        M['maxdiffEST']=float(np.abs(Pm-d[['EST1_1','EST2_1','EST3_1']].values).max())
        M['P']=Pm
M['res']=res
M['lrX4']=[x for x in res['awal']['lr'] if x['v'].startswith('X4')][0]
ev=evaluasi(d.Y_Moda.values,M['P'],nmY); M['ev']=ev
# SPSS fit (subpopulasi) dari output
M['spss']=dict(pearson=[1060.924,856,0.000],deviance=[737.690,856,0.999],cs=.391,nag=.442,mcf=.229,m2ll0=967.920,m2ll1=744.622,G=223.298)
# contoh prediksi: observasi ID 1
o=d.iloc[0]
M['obs1']=dict(X1=float(o.X1_Jarak_km),X2=int(o.X2_Jenis_Barang),X3=int(o.X3_Urgensi),Y=int(o.Y_Moda),EST=[float(o.EST1_1),float(o.EST2_1),float(o.EST3_1)],PRE=int(o.PRE_1))
def predmn(x1,x2,x3):
    out=[]
    for lab in ['Kereta','Kapal']:
        t={r_['v']:r_['B'] for r_ in res['akhir']['tab'][lab]}
        eta=t['Intercept']+t['X1']*x1+(t['X2=0'] if x2==0 else 0)+(t['X2=1'] if x2==1 else 0)+(t['X3=0'] if x3==0 else 0)
        out.append(eta)
    e=np.exp(out); den=1+e.sum()
    return out,[e[0]/den,e[1]/den,1/den]
M['obs1']['eta'],M['obs1']['p']=predmn(M['obs1']['X1'],M['obs1']['X2'],M['obs1']['X3'])
M['baru']=dict(X1=500,X2=1,X3=0); M['baru']['eta'],M['baru']['p']=predmn(500,1,0)
M['data']=d[['Y_Moda','X1_Jarak_km','X2_Jenis_Barang','X3_Urgensi','X4_Ukuran_Perusahaan']].astype(float).values.tolist()
M['P']=M['P'].tolist()
H['mn']=M

# ================= ORDINAL PENGIRIMAN =================
k,_=pyreadstat.read_sav('kirim.sav')
y=k.Y.astype(int).values-1; X1=k.X1.values; X2=k.X2.values; X3=k.X3.astype(int).values
D=(X3==0).astype(float)  # faktor X3, referensi Express (kode 1)
Z=np.column_stack([X1,X2,D]); N=len(k); J=3
def nll_po(par,Z=Z):
    th=par[:2]; b=par[2:]
    eta=Z@b
    c1=1/(1+np.exp(-(th[0]-eta))); c2=1/(1+np.exp(-(th[1]-eta)))
    p=np.column_stack([c1,c2-c1,1-c2]); p=np.clip(p,1e-300,1)
    return -np.log(p[np.arange(N),y]).sum()
r=optimize.minimize(nll_po,np.array([-1,1,0,0,0.]),method='BFGS',options={'gtol':1e-10,'maxiter':10000})
par=r.x; Hs=num_hess(nll_po,par); cov=np.linalg.inv(Hs); se=np.sqrt(np.diag(cov))
O={}
names=['θ1 (Lambat | Normal)','θ2 (Normal | Cepat)','X1','X2','[X3=0] Reguler']
O['par']=[dict(v=names[i],B=par[i],SE=se[i],W=(par[i]/se[i])**2,p=1-stats.chi2.cdf((par[i]/se[i])**2,1),OR=math.exp(par[i])) for i in range(5)]
LL1=-r.fun; njo=np.bincount(y); LL0o=(njo*np.log(njo/N)).sum()
G=-2*(LL0o-LL1)
gk=k.X1.astype(str)+'_'+k.X2.astype(str)+'_'+k.X3.astype(str)
mc=lmcoef(y,gk,3)
O.update(n=N,Ycount=njo.tolist(),LL1=LL1,LL0=LL0o,G=G,dfG=3,pG=1-stats.chi2.cdf(G,3),m2ll0=-2*(LL0o+mc),m2ll1=-2*(LL1+mc),npat=int(gk.nunique()),
         cs=1-math.exp(-G/N),mcf=1-LL1/LL0o,chikrit=stats.chi2.ppf(.95,3))
O['nag']=O['cs']/(1-math.exp(2*LL0o/N))
th=par[:2]; b=par[2:]; eta=Z@b
c1=1/(1+np.exp(-(th[0]-eta))); c2=1/(1+np.exp(-(th[1]-eta)))
Po=np.column_stack([c1,c2-c1,1-c2])
O['maxdiffEST']=float(np.abs(Po-k[['EST1_1','EST2_1','EST3_1']].values).max())
# pearson deviance per pola kovariat
dfp=pd.DataFrame({'g':gk,'y':y}); 
for j in range(3): dfp[f'p{j}']=Po[:,j]
pear=dev=0
for _,g in dfp.groupby('g'):
    nn=len(g); Ob=np.bincount(g.y,minlength=3); E=nn*g[['p0','p1','p2']].values[0]
    pear+=((Ob-E)**2/E).sum(); dev+=2*sum(o*math.log(o/e) for o,e in zip(Ob,E) if o>0)
dfgof=O['npat']*(J-1)-5
O['pearson']=[pear,dfgof,1-stats.chi2.cdf(pear,dfgof)]; O['deviance']=[dev,dfgof,1-stats.chi2.cdf(dev,dfgof)]
# parallel lines: model umum
def nll_gen(q):
    th=q[:2]; b1=q[2:5]; b2=q[5:8]
    c1=1/(1+np.exp(-(th[0]-Z@b1))); c2=1/(1+np.exp(-(th[1]-Z@b2)))
    p=np.column_stack([c1,c2-c1,1-c2]); p=np.clip(p,1e-300,1)
    return -np.log(p[np.arange(N),y]).sum()
rg=optimize.minimize(nll_gen,np.r_[par[:2],par[2:],par[2:]],method='BFGS',options={'gtol':1e-10,'maxiter':20000})
chi_pl=2*(r.fun-rg.fun)
O['pl']=dict(chi=chi_pl,df=3,p=1-stats.chi2.cdf(chi_pl,3),m2ll_gen=-2*(-rg.fun+mc),chikrit=stats.chi2.ppf(.95,3))
# deskriptif
O['X3tab']=pd.crosstab(k.X3,k.Y).values.tolist()
t=np.array(O['X3tab']); chi,p,dof,ex=stats.chi2_contingency(t,correction=False)
O['X3chi']=dict(chi=chi,p=p,df=dof,V=math.sqrt(chi/(N*1)),minex=float(ex.min()),ex=ex.tolist())
O['means']={v:[[float(k[k.Y==j+1][v].mean()),float(k[k.Y==j+1][v].std())] for j in range(3)]+[[float(k[v].mean()),float(k[v].std())]] for v in ['X1','X2']}
O['minmax']={v:[float(k[v].min()),float(k[v].max())] for v in ['X1','X2']}
o=k.iloc[0]
def predo(x1,x2,x3):
    e=par[2]*x1+par[3]*x2+par[4]*(1 if x3==0 else 0)
    a1=th[0]-e; a2=th[1]-e
    C1=1/(1+math.exp(-a1)); C2=1/(1+math.exp(-a2))
    return dict(eta=e,a=[a1,a2],C=[C1,C2],p=[C1,C2-C1,1-C2])
O['obs1']=dict(X1=float(o.X1),X2=float(o.X2),X3=int(o.X3),Y=int(o.Y),EST=[float(o.EST1_1),float(o.EST2_1),float(o.EST3_1)],PRE=int(o.PRE_1),**predo(o.X1,o.X2,o.X3))
O['baru']=dict(X1=60,X2=5,X3=1,**predo(60,5,1))
ev=evaluasi(y,Po,['Lambat','Normal','Cepat']); O['ev']=ev
O['data']=k[['Y','X1','X2','X3']].astype(float).values.tolist()
O['P']=Po.tolist()
# versi kovariat X3
O['cov_version']=dict(th1=par[0]+par[4]*-1*-1, note='')
H['or']=O
def conv(o):
    if isinstance(o,dict): return {k_:conv(v) for k_,v in o.items()}
    if isinstance(o,(list,tuple)): return [conv(v) for v in o]
    if isinstance(o,(np.floating,)): return float(o)
    if isinstance(o,(np.integer,)): return int(o)
    if isinstance(o,np.ndarray): return conv(o.tolist())
    return o
json.dump(conv(H),open('hasil.json','w'),ensure_ascii=False)
# ringkas cetak
A=res['akhir']; print('MN G',A['G'],A['dfG'],'m2ll',A['m2ll0'],A['m2ll1'],'pseudo',A['cs'],A['nag'],A['mcf'],'maxdiff',M['maxdiffEST'])
for lab in ['Kereta','Kapal']:
    for rr in A['tab'][lab]: print(lab,rr['v'],round(rr['B'],4),round(rr['SE'],3),round(rr['W'],3),round(rr['p'],3),round(rr['OR'],3))
print('LR',[(x['v'],round(x['chi'],3),x['df'],round(x['p'],3)) for x in A['lr']])
print('awal G',res['awal']['G'],'lrX4',M['lrX4'])
print('chi',{v:(round(c['chi'],3),c['df'],round(c['p'],4),round(c['V'],3),round(c['minex'],2)) for v,c in ct.items()})
e=M['ev']; print(e['CM'],e['agg']); print([(t['kelas'],round(t['auc'],3),round(t['auc_tr'],3)) for t in e['thr']])
print('obs1',M['obs1']); print('baru',M['baru'])
print('OR par');[print(x) for x in O['par']]
print('OR G',O['G'],O['pG'],O['m2ll0'],O['m2ll1'],O['cs'],O['nag'],O['mcf'],O['maxdiffEST'],'pear',O['pearson'],O['deviance'],'pl',O['pl'])
print(O['X3tab'],O['X3chi'],O['means'])
e=O['ev']; print(e['CM'],e['agg']); print([(t['kelas'],round(t['auc'],3),round(t['auc_tr'],3)) for t in e['thr']])
print([ (r_['t'],r_['TP'],r_['FN'],r_['FP'],r_['TN']) for r_ in e['thr'][0]['rows']])
print('obs1',O['obs1']); print('baru',O['baru'])
