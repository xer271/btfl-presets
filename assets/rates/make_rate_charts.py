import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, sys
out=sys.argv[1]
S,T1,T2='#191919','#efefef','#9c9c9c'; C=['#338ced','#e76624','#00a888']
def actual(x,center,mx,expo):
    e=expo/100; ax=abs(x); ef=ax*(x**5*e+x*(1-e))
    return x*center*10+max(0,mx*10-center*10)*ef
sets={'race':('Race 500 / 350 / 400', [(15,50,50),(10,35,50),(12,40,50)]),
 '650':('650 / 600 / 600',[(15,65,50),(10,60,50),(12,60,50)]),
 '720':('720 / 720 / 720, center 190',[(19,72,56),(19,72,56),(19,72,56)]),
 '800':('800 / 800 / 400',[(15,80,50),(10,80,50),(12,40,50)]),
 '850':('850 / 700 / 400',[(15,85,50),(10,70,50),(12,40,50)])}
x=np.linspace(0,1,201)
for k,(title,axes) in sets.items():
    fig,a=plt.subplots(figsize=(6,3.2),dpi=120); fig.patch.set_facecolor(S); a.set_facecolor(S)
    ends=[]
    if axes[0]==axes[1]==axes[2]:
        y=[actual(v,*axes[0]) for v in x]; a.plot(x*100,y,color=C[0],lw=2)
        a.text(101.5,y[-1],'All axes 720',color=T1,va='center',fontsize=9); axes_iter=[]
    else: axes_iter=list(zip(['Roll','Pitch','Yaw'],axes))
    for i,(name,(c,m,e)) in enumerate(axes_iter):
        y=[actual(v,c,m,e) for v in x]
        a.plot(x*100,y,color=C[i],lw=2,solid_capstyle='round',label=name)
        ends.append([y[-1],name,i])
    # direct labels, nudge apart
    ends.sort(); 
    for j in range(1,len(ends)):
        if ends[j][0]-ends[j-1][0]<60: ends[j][0]=ends[j-1][0]+60
    for yv,name,i in ends:
        real=[actual(1,*axes[i])][0]
        lab=f"{name} {real:.0f}" if not (k=='race' and name=='Roll') else "Roll 500 (or 510)"
        a.text(101.5,yv,lab,color=T1,va='center',fontsize=9)
    a.set_xlim(0,100); a.set_ylim(0,900)
    a.set_title(title,color=T1,fontsize=11,loc='left',pad=8)
    a.set_xlabel('Stick (%)',color=T2,fontsize=9); a.set_ylabel('Rate (deg/s)',color=T2,fontsize=9)
    a.tick_params(colors=T2,labelsize=8,length=0)
    a.grid(color='#2e2e2e',lw=0.8); [s.set_visible(False) for s in a.spines.values()]
    a.spines['bottom'].set_visible(True); a.spines['bottom'].set_color('#444')
    fig.subplots_adjust(left=0.11,right=0.77,top=0.87,bottom=0.16)
    fig.savefig(f'{out}/rates_{k}.png',facecolor=S); plt.close(fig)
