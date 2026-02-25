t1=0
t2=1
print(t1)
print(t2)
for i in range(8):
    next=t1+t2
    print(next)
    t1=t2
    t2=next
