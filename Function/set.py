s={10,2.0,'a','Hello'}
print(s)

S1 = set ([1,2,3,4,5,6,7,8,9,2,56,1,5])
print(S1)

s1=set([1,2,3,4,5])
t=set([6,7,8])
s1.update(t)
print(s1)

s2=set([1,2,3,4,5])
s2.add(6)
print(s2)

s3=set([1,2,3,4,5])
s3.remove(3)
print(s3)

s4=set([1,2,3,4,5])
s4.discard(3)
print(s4)


s5=set([1,2,3,4,5])
s5.pop()
print(s5)

s6=set([1,2,3,4,5])
print(len(s6))

s7=set([1,2,3,4,5])
print(3 in s7)

s8=set([1,2,3,4,5])
print(6 not in s8)

s9=set([1,2,3,4,5])
t1=set([1,2,3,4,5,6,7,8,9,10])
print(s9<=t1)

s10=set([1,2,3,4,5])
t2=set([1,2,3,4,5,6,7,8,9,10])
print(s10.issuperset(t2))

s11=set([1,2,3,4,5])
t3=set([1,2,3,4,5,6,7,8,9,10])
print(s11|t3)

s12=set([1,2,3,4,5])
t4=set([1,2,3,4,5,6,7,8,9,10])
z=s12 & t4
print(z)

s13= set([1,2,10,12])
t5=set([1,2,3,4,5,6,7,8,9,10])
s13.intersection_update(t5)
print(s13)

s14=set([1,2,10,12])
t6=set([1,2,3,4,5,6,7,8,9,10])
z=s14-t6
print(z)

s15=set([1,2,10,12])
t7=set([1,2,3,4,5,6,7,8,9,10])
s15.difference_update(t7)
print(s15)

s16=set([1,2,10,12])
t8=set([1,2,3,4,5,6,7,8,9,10])
print(s16.copy())

s17=set([0,1,2,3,4,])
print(all(s17))

s18=set([0,1,2,3,4,])
print(any(s18))

s19 = set(['a','b','c','d'])
for i in enumerate(s19):
    print(i,end=' ')

s20=set([0,1,2,3,4,5])
print(max(s20))

s21=set([0,1,2,3,4,5])
print(min(s21))

s22=set([0,1,2,3,4,5])
print(sum(s22))

s23=set([5,4,3,2,1,0])
print(sorted(s23))