#List comprehension: Every list comprehension can be rewritten as a for loop but every for loop cannot be rewritten in list comprehension
'''a=["codegnan", "python", "course"]'''
#["CODEGNAN","PYTHON","COURSE"]
'''for i in a:
    print(i.upper(),end=" ")'''


#syntax
#a=[expr for var in collection/range]

'''b=[i.upper()for i in a]
print(b)'''
#or
'''print([i.upper() for i in a])'''


#task 1
'''a=["python","java","ml"]
b=[i.title()for i in a]
print(b)'''


#task 2
'''a=[1,2,3,5,6,8,12,13]
b=[i**2 for i in a]
print(b)'''

#or
'''a=[1,2,3,5,6,8,12,13]
b=[i*i for i in a]
print(b)'''
#or
'''a=[1,2,3,5,6,8,12,13]
b=[pow(i,2)for i in a]
print(b)'''

#task 3
#if-usage in list comprehension
'''a=[i for i in range(16) if i%2==0]
print(a)'''
#this is for even numbers

'''a=[i for i in range(16) if i%2!=0]
print(a)'''
#this is for odd numbers

#task 4 all even numbers should be squares

'''a=[i*i for i in range(16) if i%2==0]
print(a)'''

#task5
fruits=["apple","grapes","mango","banana","berry","kiwi","dragon"]
'''a=[i for i in fruits if "a" in i]
print(a)'''

'''a=[i for i in fruits if "a" not in i]
print(a)'''

#task6
'''a=[i**2 if i%2==0 else i*5 for i in range(21)]
print(a)'''

#task7 output[6,6,6,6,6]
'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(len(a))]
print(c)'''
#or
'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(5)]
print(c)'''










    
