import sys; sys.path.insert(0,'/tmp/referee')
from iterate import *
import shutil
early=dict(omega_b=0.02213,omega_cdm=0.1193,A_s=2.117e-9,n_s=0.9596,tau_reio=0.0566,N_ur=2.0328,N_ncdm=1,m_ncdm=0.06)
al,ga=0.0166,1.5
variants=[('bgD',dict(Dsource='bgD')),('rhotoday',dict(rho_choice='today')),('BLtoday',dict(Mform='BLtoday')),
          ('k50',dict(kmax=50.)),('z20',dict(zmaxpk=20.)),('x3',dict(mfac=3.0)),('d3',dict(mfac=1/3.)),('ps',dict(kind='ps'))]
for tag,kw in variants:
    hist,path=iterate(early,al,ga,'/tmp/referee/itC_3.dat',nit=5,tag='v_'+tag,verbose=False,**kw)
    shutil.copy(path,'/tmp/referee/clock_%s.dat'%tag); print(tag,'done',hist[-1],flush=True)
