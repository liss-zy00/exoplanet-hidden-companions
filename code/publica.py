"""Writes results/companions.csv, the clean table for reuse."""
import pandas as pd,numpy as np
p=pd.read_csv('dados/pares.csv',dtype={'dr3':str,'source_id':str,'source_id_secondary':str}); s=pd.read_csv('dados/sobra.csv')
o=pd.DataFrame({'planet':p.pl_name,'host':p.hostname,'gaia_dr4_host':p.source_id,'gaia_dr4_companion':p.source_id_secondary,'separation_arcsec':(p.separation/1000).round(4),'separation_au':p.separation_au.round(1),'gaia_delta_g_mag':p.dG.round(3),'archive_radius_earth':p.pl_rade,'archive_star_count':p.sy_snum})
ok=o.separation_arcsec>=0.8
o['gaia_brightness_reliable']=ok; o['radius_factor_if_undiluted']=np.where(ok,p.f.round(4),np.nan)
o['companion_in_furlan_2017']=np.where(p.pl_name.isin(s.pl_name),'no',np.where((p.sy_snum==1),'yes','not checked'))
o.sort_values('separation_arcsec').to_csv('results/companions.csv',index=False); print(len(o),ok.sum(),o.companion_in_furlan_2017.value_counts().to_dict())
