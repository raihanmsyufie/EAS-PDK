import json, numpy as np, pyreadstat, statsmodels.api as sm
from statsmodels.miscmodels.ordinal_model import OrderedModel
exec(open('hitung.py').read().split("H={}")[0])   # pakai fungsi evaluasi()
out={}
# K2 churn
d,_=pyreadstat.read_sav('churn.sav')
X=sm.add_constant(d[['X1','X2','X3','X4']]); r=sm.Logit(d.Y,X).fit(disp=0)
p=r.predict(X).values; y=d.Y.astype(int).values
P=np.column_stack([1-p,p])
out['K2']=dict(kode=[0,1],nama=['Tetap','Berhenti'],y=y.tolist(),P=P.tolist(),ev=evaluasi(y,P,['Tetap','Berhenti']),sumber='Data churn pelanggan kelas, model biner X1 sampai X4')
# K3 pengiriman
H=json.load(open('hasil.json')); O=H['or']
y3=np.array([int(r_[0])-1 for r_ in O['data']]); P3=np.array(O['P'])
out['K3']=dict(kode=[1,2,3],nama=['Lambat','Normal','Cepat'],y=y3.tolist(),P=P3.tolist(),ev=evaluasi(y3,P3,['Lambat','Normal','Cepat']),sumber='Data pengiriman kelas, model ordinal')
# K4, K5 simulasi ordinal
rng=np.random.default_rng(2026)
for K,nama,th in [(4,['Rendah','Sedang','Tinggi','Sangat tinggi'],[-1.2,0.3,1.6]),(5,['Sangat rendah','Rendah','Sedang','Tinggi','Sangat tinggi'],[-2.0,-0.7,0.6,1.9])]:
    n=300; x1=rng.normal(0,1,n); x2=rng.integers(0,2,n)
    eta=1.1*x1+0.8*x2
    lat=eta+rng.logistic(0,1,n)
    yy=np.searchsorted(np.array(th),lat)
    m=OrderedModel(yy,np.column_stack([x1,x2]),distr='logit').fit(method='bfgs',disp=0,maxiter=5000)
    PP=m.predict(np.column_stack([x1,x2]))
    PP=np.round(PP,6); PP=PP/PP.sum(1,keepdims=True)
    out[f'K{K}']=dict(kode=list(range(1,K+1)),nama=nama,y=yy.tolist(),P=PP.tolist(),ev=evaluasi(yy,PP,nama),sumber=f'Data simulasi {n} observasi, model ordinal 2 prediktor')
def conv(o):
    if isinstance(o,dict): return {k:conv(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)): return [conv(v) for v in o]
    if isinstance(o,np.floating): return float(o)
    if isinstance(o,np.integer): return int(o)
    return o
json.dump(conv(out),open('hasil2.json','w'))
for k,v in out.items():
    e=v['ev']; print(k,e['CM'],round(e['agg']['acc'],3),[round(t['auc'],3) for t in e['thr']],np.bincount(v['y']))
