def partitions(n):
    a= [1 for i in range(n+2)]
    a[0]=0
    m=1
    p2=True
    while p2:
        a[m]=n
        q = m - (n==1)
        p3=True
        while p3:
            p = a[1:m+1]
            yield p
            if a[q]==2:
                a[q]=1    # p4
                q-=1
                m+=1
            else:         # p5
                if q==0:  return
                x= a[q]-1
                a[q]=x
                n=m-q+1
                m=q+1
                p3=False
                p6=True
                while p6:
                    if n<=x:  break
                    a[m]=x
                    m+=1
                    n=n-x

def partition_to_klist(p, n):
    kk = [ 0 for i in range(n+1) ]
    for x in p: kk[x] += 1
#    i=n
#    while kk[i]==0:
#        del kk[i]
#        i-=1
    return kk[1:]

def npartitions(n):
    pp = [ 1 for ni in range(n+1) ]
    pp[2] = 2
    for ni in range(3, n+1):
        #print("n=",n)
        p=0
        m=True
        for k in range(1,ni):
            k1 = k*(3*k-1)//2
            k2 = k*(3*k+1)//2
            #print(k1, k2, m)
            if ni-k1<0:
                 pp[ni]=p
                 #print("n=",n,"p=",p)
                 break
            if m:  p += pp[ni-k1]
            else:  p -= pp[ni-k1]
            if ni-k2<0:
                 pp[ni]=p
                 #print("*n=",n,"p=",p)
                 break
            if m:  p += pp[ni-k2]
            else:  p -= pp[ni-k2]
            m = not m
    return pp  

n=11
#numpartitions = npartitions(n)
#print(numpartitions)
#print("________________________________")

#mk = [[0 for k in range(n+1)] for m in range(n+1)]

def partition_counts(n, m=None, bins=None):
    if m==None:  m=n
    if bins==None:  bins=n
    print("m=", m, "bins=", bins)
    c = [0 for i in range(n+1)]
    c[1] = n
    l = [0 for i in range(n+1)]
    l[0]=1
    np=n
    while True:
         if np<=bins:  yield c[1:]	#c2
         j=l[0]			#c3
         k=l[j]
         if c[j] != 1:
              if j<=1:
                  c[1]-=2	#c4 1+1->2
                  c[2]+=1
                  l[c[1]>0]=2
                  if k != 2: l[2]=k
                  np-=1
              else:
                  c[1] = j*(c[j]-1) -1  # c5
                  if c[1]:
                        l[0]=1
                        l[1]=j+1
                  else:  l[0]=j+1
                  np += (j-1)*c[j] -j
                  c[j]=0
                  c[j+1]+=1
                  if j+1 > m: return	# in case m==2
                  if k != j+1:  l[j+1]=k
         else:      
             if k==0:  return		#c6
             c[j]=0
             c[1]=k*(c[k]-1) + j -1
             np += (k-1)*c[k] +j -k -1
             j=k
             k=l[k]
             if c[1]: 		#c7
                    l[0]=1
                    l[1]=j+1
             else: l[0]=j+1
             c[j]=0
             c[j+1]+=1
             if j+1 > m: return
             if k != j+1:  l[j+1]=k

def counts_to_p(cc):
    d=sum(cc)
    pp=[None]*d
    i=1
    j=d-1
    for ci in cc:
       for k in range(ci): 
           pp[j]=i
           j-=1
       i+=1
    return pp

#pnm[][] numb partitions of n with maxpart==m
ni=None
pnm = [[0 for m in range(ni+1)] for ni in range(n+1)]
pnm[0][0]=1

def getpnm(n,m):
    if m>n:  return 0
    return pnm[n][m]

for m in range(1, n+1):
    for ni in range(m,n+1):
         pnm[ni][m] = getpnm(ni-m,m) + getpnm(ni-1,m-1)

print("numb partitions of n with max(part)==m     row:n  col:m")
for ni in range(n+1):
    print(pnm[ni])

print("_____________________________________")

#sigpnm[][] numb patitions of n with maxpart<=m
sigpnm= [[0 for m in range(ni+1)] for ni in range(n+1)] 

for ni in range(n+1):
    sig=0
    for m in range(ni+1):
        sig+= pnm[ni][m]
        sigpnm[ni][m]=sig

print("numb partitions of n with max(part)<=m       row:n  col:m")
for ni in range(n+1):
    print(sigpnm[ni])


def rank(p):		# when number of parts<=n
    nr=sum(p)
    r=0
    for pi in p:
        if pi==1: break
        r += sigpnm[nr][pi-1]
        nr-=pi
    return r

# build pp 1 element at a time, each element nibbles r until all gone 
def unrank(r,n,m):       # r -> rth partition
    if r>= sigpnm[n][m]:
        print("r out of range")
        return []
    pp=[]
    nn=n
    mm=m   
    rr=r
    t=mm
    while nn:
        rt=sigpnm[nn][t]
        while rt>rr:
            t-=1
            rt=sigpnm[nn][t]
        pp.append(t+1)
        nn-=t+1
#        print("rr=",rr,"rt=",rt)
        rr-=rt
        if rr==0: return pp + [1]*nn
        mm=t+1
        t=min(mm,nn)


#for m in range(n+1):
#    print(mk[m])
#
#print("______________________________________")

#sigmk=[[None for m in range(n+1)] for k in range(n+1)]
#for k in range(n+1):
#    q=0
#    for m in range(n+1):
#        q+=mk[m][k]
#        sigmk[m][k]=q

#for m in range(n+1):
#    print(sigmk[m])
  
#print("______________________________________")

#qnmk number of partitions of n with max(parts)<=m  numparts=k
qnmk= [[[0 for k in range(ni+1)] for m in range(ni+1)] for ni in range(n+1)]

def get_qnmk(n,m,k):
    if n<0 or m<=0:  return 0
    if n==0 and k==0: return 1
    if m>n:  m=n
    if k<0 or k>n:  return 0
    return qnmk[n][m][k]

#q[n][m][k] divides into two cases:
#1. largest part is m.  the n-m remainder is partitioned into k-1 parts
#2. largest part is m-1 or less. this is qnmk[n][m-1][k]
#so qnmk[n][m][k] = qnmk[n-m][m][k-1] + qnmk[n][m-1][k] 
# if pi <=m then k >= n//m

for ni in range(1,n+1):
    for m in range(1,ni+1):
        for k in range(ni//m, ni+1):
            qnmk[ni][m][k] = get_qnmk(ni-m,m,k-1) + get_qnmk(ni,m-1,k)          


#sigq[n][m][k] numb of partitions of n, no part>m, numb of parts<=k
# for each n the sub-table turns out symmetric so only need compute half 
sigq = [[[0 for k in range(ni+1)] for m in range(ni+1)] for ni in range(n+1)]

for ni in range(1,n+1):
    for m in range(1,ni+1):
        sq=0
        for k in range(ni//m, ni+1):
            sq += qnmk[ni][m][k]
            sigq[ni][m][k]=sq 

print("______________________________________")
print("numb partitions of",n, "with k parts and max(part)<=m     row:m  col:k")
for m in range(n+1):
    print(qnmk[n][m])

print("______________________________________")
print("numb partitions of",n, "with at most k parts and max(part)<=m     row:m  col:k")
for m in range(n+1): 
    print(sigq[n][m])

print("_______________________________________")

def rstd_rank(p,k):	  # rank with numb parts<=k
    lp = len(p)
    if lp>k:
        print("len(p)>k ERROR")
        return None
    nr=sum(p)
    kk=k
    r=0
    for pi in p:
        if pi==1:  break;
       # print("nr=",nr, "m=",p[i]-1, "kk=",kk)
        r+= sigq[nr][pi-1][kk]
        nr-=pi
        kk=min(nr, kk-1)
    return r

def rstd_unrank(r,n,m,k):	# r -> rth partition with at most k parts
    if r>= sigq[n][m][k]:
        print("r out of range")
        return []
    pp=[]
    nn=n
    mm=m
    rr=r
    t=mm
    kk=k
    while nn:
        rt=sigq[nn][t][kk]
        while rt>rr: 
            t-=1
            rt=sigq[nn][t][kk]
        pp.append(t+1)
        nn-=t+1
        rr-=rt
        if rr==0:
        #   print("kk=",kk,"nn==",nn,"mm=",mm, end='') 
           if nn==0 : return pp
           if nn==1 : return pp + [1]
           kk=min(kk-1,nn)
           t=nn//kk
           if t*kk==nn:  return pp + [t]*kk
           d = nn%kk
           return pp + [t+1]*d + [t]*(kk-d)  
        mm=t+1
        t=min(mm,nn)
        kk=min(kk-1,nn)


# test rstd_rank and rstd_unrank
i=0
b=5
for cc in partition_counts(n, bins=b):
    p = counts_to_p(cc)
    r = rstd_rank(p, b)
    print(i, " ", r, " ",cc, "  ", p)
    up = rstd_unrank(i,n,n,b)
    if up != p:
        print("PROBLEM", up, "not equal ", p)
        break;
    i+= 1

#print("_______________________________________")

#m=6
#for r in range(sigpnm[n][m]):
#    print(r," ",unrank(r,n,m))
