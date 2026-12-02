"""Small-signal AC model of the Sunset-style preamp (J201 x4 + BC847C follower, global feedback).

Hand-built nodal analysis, NOT SPICE. Nominal J201 parameters, idealised parasitics, no transformers.
Reports loop gain, crossover frequency, phase margin and closed-loop gain over J201 spread corners.
Run:  python3 -I loop_model.py
"""
import numpy as np, itertools
from scipy.optimize import brentq
rds=100e3; Cgs=4e-12; Cgd=1.5e-12
RS=2.2e3
def bias(idss,vp):
    f=lambda i:i-(0 if -i*RS<=vp else idss*(1-(-i*RS)/vp)**2)
    i=brentq(f,1e-9,idss); return i,2*np.sqrt(i*idss)/abs(vp)
N=['g1','s1','d1','g2','g3','s3','d3','g4','e']; ix={n:k for k,n in enumerate(N)}
def build(f,idss,vp,Rf,Ccomp,Rsrc=25e3,RL=2.4e3,Re=2.2e3,beta=500,Cb=220e-9,Cc=100e-9):
    s=2j*np.pi*f; n=len(N); Y=np.zeros((n,n),complex)
    ids=lambda x: None if x=='0' else ix[x]
    def adm(a,b,y):
        a,b=ids(a),ids(b)
        if a is not None: Y[a,a]+=y
        if b is not None: Y[b,b]+=y
        if a is not None and b is not None: Y[a,b]-=y; Y[b,a]-=y
    def vccs(p,m,cp,cm,g):
        p,m,cp,cm=ids(p),ids(m),ids(cp),ids(cm)
        for node,sg in ((p,-1),(m,1)):   # current g*(vcp-vcm) leaves p, enters m  -> KCL: sum currents leaving node
            pass
        # KCL rows: current leaving node p = +g*v ; leaving node m = -g*v
        for node,sg in ((p,1),(m,-1)):
            if node is None: continue
            if cp is not None: Y[node,cp]+=sg*g
            if cm is not None: Y[node,cm]-=sg*g
    i,gm=bias(idss,vp)
    def jfet(d,g,sn):
        adm(d,sn,1/rds); adm(g,sn,s*Cgs); adm(g,d,s*Cgd); vccs(d,sn,g,sn,gm)
    jfet('d1','g1','s1'); jfet('0','g2','d1')
    jfet('d3','g3','s3'); jfet('0','g4','d3')
    adm('s1','0',1/RS); adm('s3','0',1/RS)
    adm('d1','g2',s*Cb); adm('g2','0',1/470e3)
    adm('d3','g4',s*Cb); adm('g4','0',1/470e3)
    adm('d1','g3',s*Cc); adm('g3','0',1/1e6); adm('g1','0',1/1e6)
    adm('d1','0',s*Ccomp)
    # follower
    ie=5.3e-3; gmq=ie/0.026; rpi=beta/gmq; cpi=gmq/(2*np.pi*300e6)-2e-12
    adm('d3','e',1/rpi); adm('d3','e',s*cpi); adm('d3','0',s*2e-12)
    vccs('0','e','d3','e',gmq)   # collector at ac ground: current into e = gm*(vb-ve)
    adm('e','0',1/Re+1/RL)
    # feedback network e -> s1 via Rf (Cf=large, ignore)
    adm('e','s1',1/Rf)
    return Y
def closed(f,**k):
    Y=build(f,**k); Rsrc=k.get('Rsrc',25e3)
    I=np.zeros(len(N),complex); I[ix['g1']]=1/Rsrc; Y[ix['g1'],ix['g1']]+=1/Rsrc
    v=np.linalg.solve(Y,I); return v[ix['e']]
def loop(f,**k):
    # break Rf at s1 side: drive Rf from test source vt=1 at the s1 end, measure e (vin=0, g1 grounded through Rsrc)
    Y=build(f,**k); Rf=k['Rf']
    # remove Rf connection e-s1 and re-add: current into e through Rf from vt, and s1 side loaded by Rf to ground(vt side is source)
    # Simplest: Rf from e goes to s1; broken: e->Rf->(ground), and s1 driven by vt through Rf.
    Y2=Y.copy(); a,b=ix['e'],ix['s1']; y=1/Rf
    Y2[a,a]-=y; Y2[b,b]-=y; Y2[a,b]+=y; Y2[b,a]+=y
    Y2[a,a]+=y            # e side terminated to ground through Rf
    Y2[b,b]+=y            # s1 side sees Rf to ac-ground source...
    I=np.zeros(len(N),complex); I[b]=y*1.0   # vt=1 applied via Rf at s1 side
    v=np.linalg.solve(Y2,I); return -v[a]
fs=np.logspace(2,8,600)
print("Rf   Ccomp  corner(Idss,Vp)   T@1k   fc     PM   |  closed-loop gain@1k  -3dB BW")
for Rf,Cc_,(idss,vp) in itertools.product((24.2e3,122e3),(0,47e-12,100e-12,220e-12),((0.3e-3,-1.4),(0.6e-3,-0.9),(1.0e-3,-0.5))):
    kw=dict(idss=idss,vp=vp,Rf=Rf,Ccomp=Cc_)
    T=np.array([loop(f,**kw) for f in fs]); mag=20*np.log10(abs(T)); ph=np.degrees(np.unwrap(np.angle(T)))
    t1k=mag[np.argmin(abs(fs-1e3))]
    up=np.where(mag>=0)[0]; k0=up[-1]; fc=fs[k0]; pm=180+ph[k0] if k0<len(fs)-1 else float('nan')
    cl=np.array([abs(closed(f,**kw)) for f in fs]); c1=cl[np.argmin(abs(fs-1e3))]
    bw=fs[np.where(cl<c1/np.sqrt(2))[0][np.where(fs[np.where(cl<c1/np.sqrt(2))[0]]>1e3)[0][0]]] if (cl<c1/np.sqrt(2)).any() else None
    pk=20*np.log10(cl.max()/c1)
    print(f"{Rf/1e3:5.1f}k {Cc_*1e12:4.0f}p ({idss*1e3:.1f}mA,{vp:4.1f}V) {t1k:5.1f}dB {fc/1e3:6.0f}k {pm:6.1f}° | {20*np.log10(c1):5.1f}dB  BW {bw/1e3 if bw else 0:6.0f}k  peak {pk:4.1f}dB")
