import pandas as pd
s=pd.read_csv('dados/sobra.csv',dtype={'dr3':str,'source_id':str,'source_id_secondary':str})
s=s[~s.pl_name.str.startswith('Kepler')&(s.pl_name!='KOI-984 b')].drop_duplicates('dr3')
s.to_csv('dados/fora.csv',index=False)
print(len(s)); print(s[['pl_name','hostname','sep','separation_au','dG','pl_rade','pl_radeerr1','aumento%','source_id','source_id_secondary','ra','dec']].round(4).to_string(index=False))
