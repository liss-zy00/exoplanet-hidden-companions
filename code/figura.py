"""Gaia DR4 brightness difference minus imaging, against separation."""
import re,runpy,io,contextlib
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('code/calibra.py')
q=g['q']; q=q[q.d.notna()&~q.KOI.duplicated(keep=False)]; plt.rcParams['font.family']='DejaVu Sans'
fig,ax=plt.subplots(figsize=(9,4.2),dpi=160); fig.subplots_adjust(left=.09,right=.97,top=.8,bottom=.14)
ax.axvspan(0,.8,color='#f3f3f3',lw=0); ax.axhline(0,color='#666666',lw=1.5,dashes=(6,4)); ax.scatter(q.sep,q.erro,s=46,color='#257de0',edgecolor='white',lw=1.5,zorder=3)
ax.text(.42,2.5,'closer than 0.8″: unreliable',ha='center',fontsize=9,color='#666666'); ax.text(3.97,-.27,'agreement: 0',ha='right',fontsize=9,color='#666666')
for n in ('Kepler-336 c','Kepler-746 b'):
    r=q[q.pl_name==n]
    if len(r): ax.annotate(n[:-2],(r.sep.iloc[0],r.erro.iloc[0]),xytext=(9,-3),textcoords='offset points',fontsize=9,color='#191919')
ax.set_xlim(0,4); ax.set_ylim(-3,2.8); ax.set_xlabel('Separation between the two stars (arcsec)',fontsize=10,color='#666666'); ax.set_ylabel('Gaia − imaging (mag)',fontsize=10,color='#666666')
ax.tick_params(length=0,colors='#666666'); ax.grid(color='#e6e6e6',lw=.8); ax.set_axisbelow(True); [s.set_visible(False) for s in ax.spines.values()]
fig.text(.015,.93,'Gaia brightness fails for very close pairs',fontsize=13,weight='bold',color='#191919'); fig.text(.015,.865,f'Error of the brightness difference for {len(q)} Kepler companions also seen in high-resolution images',fontsize=10,color='#666666')
fig.savefig('results/gaia_vs_imaging.png',facecolor='white'); 
far=q[q.sep>=.8].erro.abs(); near=q[q.sep<.8].erro.abs(); print('pares unicos',g['j'].KOI.nunique(),'| <0.8:',len(near),'mediana',round(near.median(),2),'max',round(near.max(),2),'| >=0.8:',len(far),'mediana',round(far.median(),2),'>0.5 mag:',(far>.5).sum())
print(len(q),q.sort_values('erro')[['pl_name','sep','erro']].iloc[[0,1,2,-3,-2,-1]])
