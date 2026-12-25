"""lokale assen: x oost, y noord (RD min 78850 / 390170), z = 0 = terras voor de deur = NAP + 5,8 m"""
import numpy as np,os
P=os.path.dirname(os.path.abspath(__file__)); a,h=78780,390250; O=(78850.,390170.); D=np.load(P+'/dsm.npy'); T=np.load(P+'/dtm.npy')
def lok(X,Y): return np.asarray(X,float)-O[0],np.asarray(Y,float)-O[1]
def _v(A,x,y): i=np.clip(((h-O[1]-np.asarray(y))*2).astype(int),0,A.shape[0]-1); j=np.clip(((np.asarray(x)+O[0]-a)*2).astype(int),0,A.shape[1]-1); return A[i,j]
def H(x,y): return _v(D,x,y)
def HT(x,y): return _v(T,x,y)
