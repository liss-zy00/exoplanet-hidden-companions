import pandas as pd
p=pd.read_csv('dados/planetas.csv'); p['dr3']=p.gaia_dr3_id.astype(str).str.extract(r'(\d{10,})')[0]
t=p[(p.tran_flag==1)&p.dr3.notna()]; h=t.drop_duplicates('dr3'); print('planetas em transito',(p.tran_flag==1).sum(),'com id',len(t),'estrelas',len(h),'com sy_snum>1:',(h.sy_snum>1).sum())
ids=list(h.dr3)
for i in range(4):
    x=','.join(ids[i::4])
    open(f'dados/qn{i}.txt','w').write(f"SELECT dr3_source_id,dr4_source_id,angular_distance,magnitude_difference FROM gaiadr4.dr3_neighbourhood WHERE dr3_source_id IN ({x})")
