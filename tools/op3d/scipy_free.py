import math
def spline(pts,step):
    P=[pts[0]]+list(pts)+[pts[-1]];dense=[]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        for k in range(40):
            t=k/40;t2=t*t;t3=t2*t
            dense.append(tuple(.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    dense.append(pts[-1]);out=[dense[0]];acc=0
    for a,b in zip(dense,dense[1:]):
        acc+=math.dist(a,b)
        if acc>=step:out.append(b);acc=0
    return out
