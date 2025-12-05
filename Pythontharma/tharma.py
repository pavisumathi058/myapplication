'''n=int(input())
l=[ ]
k=[ ]
v=[ ]
for i in range(n):
    h=[i for i in input().split()[:2]]
    l.append(h)
for i in range(n):
    if l[i][0] not in k:
        k.append(l[i][0])
        h=[ ]
        for j in range(n):
            if l[i][0]==l[j][0]:
                h.append(l[j][1])
        v.append(h)
p=dict(zip(k,v))
print(p)'''






n=int(input())
m=int(input())
l=[ ]
for i in range(n):
    h=[int(i) for i in input().split()[:m]]
    l.append(h)
for i in range(n):
    for j in range(n):
        s=0
        for k in range (m):
            s+=l[i][k]*l[j][k]
        print(s,end=' ')
    print()



'''n=int(input())
for i in range(1,n+1):
     s=0
     for j in range(1,i):
        if i%j==0:
            s+=j
        if i==s:
           print(s)'''

