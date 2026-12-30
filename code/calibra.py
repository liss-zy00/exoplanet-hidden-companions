import pandas as pd,numpy as np,glob
b=pd.concat([pd.read_csv(f,dtype={'dr3_source_id':str,'source_id':str}) for f in glob.glob('dados/r_b?.csv')])
a=pd.concat([pd.read_csv(f,dtype={'dr3_source_id':str,'source_id':str}) for f in glob.glob('dados/r_a?.csv')])
p=pd.read_csv('dados/planetas.csv',low_memory=False)
koi=pd.read_csv('dados/koi.csv')
# tabela 8: colunas separadas por espaco
cols=['KOI','ID','k1','k2','d','ed','pa','epa']
for n in ['U','B','V','F555W','F775W','i','z','LP600','562','692','880','J','H','K']: cols+=[n,'e'+n]
rows=[]
for l in open('dados/furlan/src/Table8.txt'):
    t=l.split()
    if len(t)>=36 and t[0].isdigit() and len(t[1])<=2: rows.append(t[:36])
f=pd.DataFrame(rows,columns=cols)
for c in cols:
    if c not in('ID','k1','k2'): f[c]=pd.to_numeric(f[c],errors='coerce')
f=f.replace(99.99,np.nan)
f['dopt']=f[['LP600','692','i','F775W']].bfill(axis=1).iloc[:,0]; f['dK']=f['K']
m=pd.read_csv('dados/pares.csv',dtype={'dr3':str,'source_id':str}); m=m.merge(koi[['kepler_name','kepoi_name']],left_on='pl_name',right_on='kepler_name')
m['KOI']=m.kepoi_name.str[1:6].astype(int); m=m.drop_duplicates('KOI')
j=m.merge(f,on='KOI'); j['sep']=j.separation/1000
j=j[(j.sep-j.d).abs()<0.12].copy()
j['erro']=j.dG-j.dopt
j=j.sort_values('sep')
print(len(j),'companheiras do Gaia confirmadas em foto'); print(j[['pl_name','KOI','sep','d','dG','dopt','dK','sy_snum']].round(2).to_string(index=False))
q=j.dropna(subset=['erro'])
for lo,hi in [(0,.5),(.5,.8),(.8,1.2),(1.2,2),(2,4)]:
    s=q[(q.sep>=lo)&(q.sep<hi)]; print(lo,hi,len(s),'erro mediano',round(s.erro.median(),2),'espalhamento',round(s.erro.std(),2))
s=m[m.sy_snum==1]; print('estrelas Kepler ditas sozinhas:',len(s),'; ja no Furlan:',s.KOI.isin(j.KOI).sum())
print('\n=== NAO ESTAO NO FURLAN')
allm=pd.read_csv('dados/pares.csv',dtype={'dr3':str,'source_id':str}).merge(koi[['kepler_name','kepoi_name']],left_on='pl_name',right_on='kepler_name',how='left')
allm['KOI']=pd.to_numeric(allm.kepoi_name.str[1:6],errors='coerce'); allm['sep']=allm.separation/1000
n=allm[(allm.sy_snum==1)&~allm.KOI.isin(j.KOI)].copy()
known=set(f.KOI); n['outra_no_furlan']=n.KOI.isin(known)
n['aumento%']=(n.f-1)*100
print(n.dr3.nunique(),'estrelas')
print(n.sort_values('aumento%',ascending=False)[['pl_name','kepoi_name','disc_facility','sep','dG','pl_rade','pl_radeerr1','dados/r_novo','aumento%','ruwe','sy_gaiamag','plx','outra_no_furlan']].head(32).round(2).to_string(index=False))
n.to_csv('dados/sobra.csv',index=False)
