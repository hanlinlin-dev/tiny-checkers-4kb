import json,os,sys,urllib.request
def fr(i):
 r=i//4;return 2*(i%4)+(r&1),r
def ix(f,r):
 return 4*r+(f-(r&1))//2 if 0<=f<8 and 0<=r<8 else -1
TB=[]
for i in range(32):
 f,r=fr(i);t=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  t.append((ix(f+df,r+dr),ix(f+2*df,r+2*dr)))
 TB.append(t)
NM=["abcdefgh"[fr(i)[0]]+str(fr(i)[1]+1) for i in range(32)]
MD={1:(0,1),3:(2,3)}
CR={1:7,3:0}
def jumps(b,s,i,p,ds,path,caps,out):
 grew=False
 for d in ds:
  mid,land=TB[i][d]
  if land<0 or b[land]:continue
  q=b[mid]
  if not q or (q<3)==(s>0):continue
  b[i]=0;b[mid]=0;b[land]=p;grew=True
  if p in CR and land//4==CR[p]:out.append((path+(land,),caps+(mid,),True))
  else:jumps(b,s,land,p,ds,path+(land,),caps+(mid,),out)
  b[i]=p;b[mid]=q;b[land]=0
 if not grew and caps:out.append((path,caps,False))
def gen(b,s):
 mine=(1,2) if s>0 else(3,4);caps=[]
 for i in range(32):
  p=b[i]
  if p in mine:jumps(b,s,i,p,(0,1,2,3) if p%2==0 else MD[p],(i,),(),caps)
 if caps:
  caps.sort(key=lambda m:-sum(300 if b[c]%2==0 else 100 for c in m[1]))
  return caps
 out=[]
 for i in range(32):
  p=b[i]
  if p in mine:
   for d in((0,1,2,3) if p%2==0 else MD[p]):
    j=TB[i][d][0]
    if j>=0 and not b[j]:out.append(((i,j),(),p in CR and j//4==CR[p]))
 def gn(m):
  (i,j),_,cr=m;p=b[i]
  if cr:return 500
  t=MP if p%2 else KP
  return t[j if p<3 else 31-j]-t[i if p<3 else 31-i]
 out.sort(key=gn,reverse=True)
 return out
def ap(b,mv):
 path,caps,cr=mv;p=b[path[0]];b[path[0]]=0
 for c in caps:b[c]=0
 b[path[-1]]=p+1 if cr else p
def un(b,mv,sv):
 path,caps,cr=mv;p=b[path[-1]];b[path[-1]]=0;b[path[0]]=p-1 if cr else p
 for c,q in zip(caps,sv):b[c]=q
MP="1010101004060604050808050610100608121208121616122024242000000000"
KP="02202662288228822882288226620220"
MP=[int(MP[2*i:2*i+2]) for i in range(32)]
KP=[int(c) for c in KP]
def ev(b):
 s=0;mob=0
 for i in range(32):
  p=b[i]
  if not p:continue
  if p==1:s+=100+MP[i]
  elif p==2:s+=300+KP[i]
  elif p==3:s-=100+MP[31-i]
  else:s-=300+KP[31-i]
  for d in((0,1,2,3) if p%2==0 else MD[p]):
   j=TB[i][d][0]
   if j>=0 and not b[j]:mob+=1 if p<3 else -1
 return s+3*mob
INF=10**9
nd=0
BUD=10000
TT={}
def sr(b,s,dep,a,be,q):
 global nd;nd+=1
 if nd>BUD or q>=40:return 0 if q>=40 else ev(b)*s
 mv=gen(b,s)
 if not mv:return -100000-dep
 if dep<=0:
  if mv[0][1]:dep=1
  else:return ev(b)*s
 k=(bytes(b),s,dep)
 if k in TT:return TT[k]
 bst=-INF;cut=False
 for m in mv:
  sv=[b[c] for c in m[1]];ap(b,m)
  v=-sr(b,-s,dep-1,-be,-a,0 if m[1] else q+1)
  un(b,m,sv)
  if nd>BUD:return ev(b)*s
  if v>bst:bst=v
  if v>a:a=v
  if a>=be:cut=True;break
 if not cut and len(TT)<400000:TT[k]=bst
 return bst
def choose(b,s,q,legal):
 global nd,BUD
 n=sum(1 for p in b if p)
 BUD=8000 if n>14 else 12000 if n>8 else 16000
 ms=gen(b,s);bs={}
 for m in ms:bs["".join(NM[i] for i in m[0])]=m
 pool=[x for x in legal if x in bs] or list(bs)
 if len(pool)==1:return pool[0]
 bstr,bv=pool[0],-INF;dep=1
 while dep<=40:
  nd=0;cstr,cv=pool[0],-INF;a=-INF
  for x in pool:
   m=bs[x];sv=[b[c] for c in m[1]];ap(b,m)
   v=-sr(b,-s,dep-1,-INF,-a if a!=-INF else INF,0 if m[1] else q+1)
   un(b,m,sv)
   if v>cv:cv,cstr=v,x
   if v>a:a=v
  if nd>BUD:break
  bstr,bv=cstr,cv
  if cv>90000:break
  dep+=1
 return bstr
U=os.environ["MAKEFUN_ENV_URL"]
CH={".":0,"b":1,"B":2,"w":3,"W":4}
def post(p,body):
 rq=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(rq) as rs:return json.load(rs)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  pt=g["position"].split()
  mv=choose([CH[c] for c in pt[0]],1 if pt[1]=="b" else -1,int(pt[2]),g["legal_moves"])
  g=post("/move",{"game":g["game"],"move":mv})
