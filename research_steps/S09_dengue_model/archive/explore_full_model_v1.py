import sys, numpy as np, pandas as pd, json
sys.path.insert(0,'/home/claude/sdsu-research-2026-2027/research_steps'); import common, importlib.util
sp=importlib.util.spec_from_file_location('s4','/home/claude/sdsu-research-2026-2027/research_steps/S04_mosquito/step_code.py'); S4=importlib.util.module_from_spec(sp); sp.loader.exec_module(S4)
p=common.read_results('S02_temperature_fit','two_waves')['params_all_years']
daily=pd.read_csv('/home/claude/sdsu-research-2026-2027/figures/S01_data/common/daily_data.csv'); y=daily['dengue_cases_corrected'].to_numpy(float)
NH=10_278_882.0; mu_h=4.22e-5; Lam=mu_h*NH; b=0.1; gh=0.1; ah=0.1; k=0.5
def gm(T): return np.exp(0.0768*T)/(5e4/3)
def bm(T): x=np.maximum(T,0); return 1e-6 + x**7/(18.9871**7+x**7)
def bh(T): ins=(T>=12.286)&(T<=32.461); return np.where(ins,1e-6+1.044e-3*T*(T-12.286)*np.sqrt(np.clip(32.461-T,0,None)),1e-6)
OM=2*np.pi/365
def Tsmooth(t): return p['T_m']+p['eps_1']*np.sin(OM*(t+p['phi_1']))+p['eps_2']*np.sin(2*OM*(t+p['phi_2']))+p['eps_d_bar']*np.sin(2*np.pi*(t+p['phi_d']))
def sim(ratio, hi0_frac, hr0_frac, W=365, ndays=1096):
    ratio=np.atleast_1d(ratio); G=len(ratio); C=ratio*NH
    dt=1/24; A=C/2; Ms=C/2; Me=np.zeros(G); Mi=np.zeros(G)
    Hi=np.full(G,hi0_frac*NH); Hr=np.full(G,hr0_frac*NH); He=np.zeros(G); Hs=NH-Hi-Hr
    out=np.zeros((ndays,G)); acc=np.zeros(G)
    for n in range(int((W+ndays)/dt)):
        t=-W+n*dt; T=Tsmooth(t); NM=Ms+Me+Mi; Nh=Hs+He+Hi+Hr
        dA=k*S4.delta(T)*np.maximum(1-A/C,0)*NM-(S4.theta(T)+S4.mu_a(T))*A
        inf_m=b*bm(T)*Ms*Hi/Nh; inf_h=b*bh(T)*Hs*Mi/Nh; mum=S4.mu_m(T)
        dMs=S4.theta(T)*A-inf_m-mum*Ms; dMe=inf_m-(gm(T)+mum)*Me; dMi=gm(T)*Me-mum*Mi
        dHs=Lam-mu_h*Hs-inf_h; dHe=inf_h-(gh+mu_h)*He; newc=gh*He; dHi=newc-(ah+mu_h)*Hi; dHr=ah*Hi-mu_h*Hr
        A+=dA*dt; Ms+=dMs*dt; Me+=dMe*dt; Mi+=dMi*dt; Hs+=dHs*dt; He+=dHe*dt; Hi+=dHi*dt; Hr+=dHr*dt
        if t>=0:
            acc+=newc*dt
            if (n+1)%24==0: out[int(round(t+dt))-1]=acc; acc[:]=0
    return out
ratios=np.array([0.5,1,2,4,8,16])
for hr0 in [0.0,0.3,0.6]:
    o=sim(ratios,1e-5,hr0)
    print('Hr0',hr0, 'total new infectious 2022-24 by ratio:', np.round(o.sum(0)/1e3,1).tolist(), 'k; peak day', o.argmax(0).tolist())
