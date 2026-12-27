# Draws the rate charts used in the xer rate preset descriptions.
# Run: python3 make_rate_charts.py <output folder>
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, sys
out=sys.argv[1]
S,T1,T2,G='#191919','#efefef','#9c9c9c','#2e2e2e'; C=['#338ced','#e76624','#00a888']
AX=['Roll','Pitch','Yaw']
# set label: (center, max, expo) for roll, pitch, yaw (Betaflight Actual rates)
SETS={'500':[(150,500,.5),(100,350,.5),(120,400,.5)],
      '510':[(150,510,.5),(100,350,.5),(120,400,.5)],
      '650':[(150,650,.5),(100,600,.5),(120,600,.5)],
      '720':[(190,720,.56)]*3,
      '800':[(150,800,.5),(100,800,.5),(120,400,.5)],
      '850':[(150,850,.5),(100,700,.5),(120,400,.5)]}
def actual(x,c,m,e): return x*c+max(0,m-c)*abs(x)*(x**5*e+x*(1-e))
x=np.linspace(0,1,201)
def panel(a,name):
    a.set_facecolor(S)
    for i,(c,m,e) in enumerate(SETS[name]):
        a.plot(x*100,[actual(v,c,m,e) for v in x],color=C[i],lw=2,solid_capstyle='round')
    a.set_title(name,color=T1,fontsize=12,loc='left',pad=4,fontweight='bold')
    a.set_xlim(0,100); a.set_ylim(0,900); a.set_xticks([0,50,100]); a.set_yticks([0,300,600,900])
    a.tick_params(colors=T2,labelsize=8,length=0); a.grid(color=G,lw=0.8)
    for s in a.spines.values(): s.set_visible(False)
def legend(a):
    a.axis('off'); a.set_facecolor(S)
    for i,n in enumerate(AX):
        a.plot([0.1,0.3],[0.75-i*0.22]*2,color=C[i],lw=2.5); a.text(0.36,0.75-i*0.22,n,color=T1,va='center',fontsize=11)
    a.text(0.1,0.02,'x: stick %   y: deg/s',color=T2,fontsize=9)
    a.set_xlim(0,1); a.set_ylim(0,1)
def figure(names,fn,cols):
    rows=-(-(len(names)+1)//cols)
    fig,axs=plt.subplots(rows,cols,figsize=(2.6*cols,2.0*rows),dpi=120,squeeze=False)
    fig.patch.set_facecolor(S); axs=axs.ravel()
    for a,n in zip(axs,names): panel(a,n)
    legend(axs[len(names)])
    for a in axs[len(names)+1:]: a.axis('off')
    fig.tight_layout(pad=0.6,h_pad=0.8,w_pad=0.6); fig.savefig(f'{out}/{fn}',facecolor=S); plt.close(fig)
figure(['500','510'],'rates_race.png',4)
figure(['500','510','650','720','800','850'],'rates_freestyle.png',4)
