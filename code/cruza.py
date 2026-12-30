import glob,numpy as np,pandas as pd
rd=lambda x: pd.concat([pd.read_csv(f,dtype={c:str for c in ('dr3_source_id','source_id','source_id_secondary')}) for f in glob.glob(f'dados/r_{x}?.csv')])
a,b,c=rd('a'),rd('b'),rd('c'); a=a[a.probable_match.astype(str).str.lower().isin(['true','1','t'])] if a.probable_match.notna().any() else a
a=a.drop_duplicates('dr3_source_id')
p=pd.read_csv('dados/planetas.csv'); p['dr3']=p.gaia_dr3_id.astype(str).str.extract(r'(\d{10,})')[0]; p=p[(p.tran_flag==1)&p.dr3.notna()].merge(a.rename(columns={'dr3_source_id':'dr3','parallax':'plx'}),on='dr3',suffixes=('','_g'))
print('estrelas achadas no DR4',a.shape[0],'| hosts com par (primaria)',b.dr3_source_id.nunique(),'(secundaria)',c.dr3_source_id.nunique())
b=b[b.source_id.isin(a.source_id)].rename(columns={'dr3_source_id':'dr3'})
m=p.merge(b[['dr3','source_id_secondary','separation','separation_au','g2','bprp2','total_mass_from_separation_au']],on='dr3')
m['dG']=m.g2-m.phot_g_mean_mag; m['f']=np.sqrt(1+10**(-.4*m.dG)); m['dados/r_novo']=m.pl_rade*m.f
m.to_csv('dados/pares.csv',index=False)
print('planetas em pares',len(m),'estrelas',m.dr3.nunique(),'| arquivo diz estrela unica:',m[m.sy_snum==1].dr3.nunique())
s=m[(m.sy_snum==1)].sort_values('f',ascending=False)
pd.set_option('display.width',240)
print(s[['pl_name','disc_facility','disc_year','phot_g_mean_mag','dG','separation','separation_au','pl_rade','pl_radeerr1','dados/r_novo','f','pl_bmassprov','ruwe','ipd_frac_multi_peak']].head(45).round(2).to_string(index=False,max_colwidth=28))
