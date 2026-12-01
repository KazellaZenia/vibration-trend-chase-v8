import json,os
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(I)[0]
t,v=json.load(open(I+'/'+f)).values()
m=lambda a:sorted(a)[len(a)//2]
H=max(v)/10
T,V=zip(*[z for z in zip(t,v)if z[1]>H]);n=len(T)
g='insufficient_data';o=None
if n>14 and T[-1]-T[0]>=14:
 q=n//4 or 5;B=m(V[:q]);L=m(V[-q:]);R=m(V[-3:])
 D=m([abs(x-B)for x in V[:q]])
 S=[m(V[i:i+3])for i in range(n)];P=max(S)
 k=P>1.4*B and S.index(P)<n*.85 and R<1.5*B and sum(x>(P+B)/2 for x in S)>4
 E=P if k else L
 if L/B>1.15 or k:
  W=(B+E)/2
  c=next((j for j in range(n-5)if S[j]>W and(k or S[j+5]>(W+E)/2)),n-1)
  i=next((j for j in range(c)[::-1]if S[j]<=B+1.5*D),-1)
  z=i+1
  if n-z>5 and T[-1]-T[z]>=7:
   o=T[z]
   if k:g='spike_recovery'
   else:
    Y=V[z:];h=len(Y)//2;g='sustained_rise'if m(Y[h:])/m(Y[:h])>1.15 else'step_stable'
 elif R<=1.3*B:g='no_change'
json.dump({'label':g,'onset_time':o},open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w'))
