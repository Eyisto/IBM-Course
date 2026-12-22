from analysis import scores, tree_matrix
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib.ticker import PercentFormatter
d=pd.read_csv('dataset_part_2.csv')
blue='#175b98'
plt.rcParams.update({'font.size':13,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#9bb0c0','text.color':'#163958','axes.labelcolor':'#163958'})
for n in [20,21,22,23,24,25,45,46]:
 f,a=plt.subplots(figsize=(8.5,5))
 a.set_axisbelow(True)
 if n in [20,21,23,24]:
  x='FlightNumber' if n in (20,23) else 'PayloadMass'
  y='Orbit' if n>22 else 'LaunchSite'
  names=d[y].unique().tolist()
  for k,c,t in [(0,'#c76027','Other'),(1,blue,'Success')]:
   z=d[d.Class==k]
   a.scatter(z[x],[names.index(v)+(k-.5)*.26 for v in z[y]],c=c,label=t,s=50,alpha=.82,marker='o' if k else 'X')
  a.set_yticks(range(len(names)),names);a.set_ylim(-.6,len(names)-.4)
  a.set_xlabel('Flight number' if n in (20,23) else 'Payload mass (kg)')
  a.legend(loc='lower center',bbox_to_anchor=(.5,1),ncol=2,frameon=False)
  a.grid(color='#e2eaf1')
 if n==22:
  u=d.groupby('Orbit').Class.agg(['sum','size','mean']).sort_values('mean')
  a.barh(u.index,u['mean'],color=blue);a.set_xlim(0,1.45);a.set_xticks([0,.25,.5,.75,1]);a.xaxis.set_major_formatter(PercentFormatter(1))
  for i,(_,v) in enumerate(u.iterrows()):a.text(v['mean']+.025,i,f"{v['mean']:.0%} ({v['sum']:.0f}/{v['size']:.0f})",va='center',fontsize=11)
 if n==25:
  u=d.groupby(d.Date.str[:4].astype(int)).Class.mean()
  a.plot(u.index,u,marker='o',color=blue,lw=3);a.set_ylim(-.04,1);a.yaxis.set_major_formatter(PercentFormatter(1));a.grid(axis='y',color='#dae6ee');a.set_ylabel('Share of successful outcomes')
 if n==45:
  a.barh(['Logistic regression','SVM','Decision tree','KNN'],scores,color=[blue,blue,'#087e71',blue])
  a.set_xlim(0,1);a.xaxis.set_major_formatter(PercentFormatter(1));a.bar_label(a.containers[0],labels=[f'{s:.1%}' for s in scores],padding=5);a.set_xlabel('Test accuracy (18 flights)')
 if n==46:
  v=tree_matrix;a.imshow(v,cmap='Blues',vmin=0,vmax=12)
  a.set_xticks([0,1],['Other','Success']);a.set_yticks([0,1],['Other','Success']);a.set_xlabel('Predicted outcome');a.set_ylabel('Observed outcome')
  for i,j in np.ndindex(2,2):a.text(j,i,str(v[i][j]),ha='center',va='center',fontsize=28,color='white' if i==j==1 else blue)
 f.tight_layout();f.savefig(str(n)+'.png',dpi=155)
