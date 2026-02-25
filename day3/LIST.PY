# list
# list indices
# list slicing
# list methods
# list operation
# map reduce filter

list=[1,2,3,45,2]
print([4])
#listslicing makes a new data
#syntax [start indes(included):end index(excluded)]

#!) list operation
a=[1,2,3]
b=[4,5]
print(a+b)

#2)repetition opr(*)
num=[1,2]
print(num*3)

#3)membership opr(in,not in)
fruits=["apple","banana","citrous"]
print("apple" in fruits)
print("graps" not in fruits)

#comparison opr
listone=[1,2,3]
listtwo=[1,2,4]
print(listone==listtwo)
print(listone<listtwo)

#list methods
#1)append
num=[1,2,4]
# num.append(4)
# print(num)

#insert
num.insert(2,5)
print(num)

#extend
a=[1,2]
b=[3,4]
a.extend(b)
print(a)

#remove
num=[1,2,3,4]
num.remove(2)
print(num)

#pop
num=[10,20,30]
num.pop(1)
print(num)

#clear
num.clear()
print(num)

#index
num=[10,2,3,5]
print(num.index(2))
num[2]
#count
print(num.count(2))

#sort
a=[22,3,4,5,67,7]
a.sort()
print(a)
a.sort(reverse=True)
print(a)

#copy
b=a.copy()
print(b) 
