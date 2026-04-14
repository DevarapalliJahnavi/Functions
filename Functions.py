#Function : A function is a block of organized,reusable code and that is used to perform a single or multiple tasks.
#Python gives inbulid functions like print,you can make your own functions also and this are called User defined function.
#Function blocks begin with the keyword def()and followed by the function name and paranthese().

'''a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

'''a=100
b=200
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

'''a=1000
b=2000
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

'''def calculate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''def calculate(a,b):
    print("the integer division is",a//b)
    print("the modulus is",a%b)
    print("the power is",a**b)
calculate(10,20)
calculate(2,4)
calculate(5,8)'''

'''def calculate(x,y):
    print("integer division is",x//y)
    print("the modulus is",x%y)
    print("the power is",x**y)
calculate(4,2)
calculate(6,8)
calculate(10,15)'''

'''def add(a,b):
 print(a+b)
add(4,5)'''


'''while True:
    def cal():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
cal()'''


'''while True:
    def fullname():
        fname=input("first name")
        lname=input("last name")
        print((fname+" "+lname).title())
    fullname()'''

#print v/s return:
#print just shows the human user output in a console , and return is used to terminate the function and gives back a value from the function.

'''def mul(a,b):
    print(a*b)
mul(2,4)'''

'''def mul(a,b):
    return a*b
print(mul(4,5))'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(5,8)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    #return(c)
    #return(d)
    #return(e)
    return c,d,e
print(cal(5,8))'''

'''while True:
      def cal():
          a=int(input("a value"))
          b=int(input("b value"))
          print(a,b)
          option=int(input(choose the option
                            1.add
                            2.sub
                            3.mul))
          if option==1:
            print("the sum is",a+b)
          elif option==2: 
            #print("the diff is",a-b)
          elif option==3:
            print("the product is",a*b)
            else:
            print("invalid option")
            break
      cal()'''


'''def add():
    print(a+b)
def sub():
    print(a-b)
def mul():
    print(a*b)
while True:
    a=int(input("a value"))
    b=int(input("b value"))
    option=int(input(choose the option
                     1.add
                     2.sub
                     3.mul))
    if option==1:
        add()
    if option==2:
        sub()
    if option==3:
        mul()'''
                
#splitbill

'''def splitbill():
    a=int(input("enter the total no.of friends"))
    b=int(input("enter the amount"))
    print("per head bill is",b//a)
splitbill()'''

'''def splitbill():
    a=int(input("entrer the total no.of friends"))
    b=int(input("enter the amount"))
    print("per head bill is {}".format(b//a))
splitbill()'''

'''def splitbill():
    a=int(input("entrer the total no.of friends"))
    b=int(input("enter the amount"))
    print(f"per head bill is {b//a}")
splitbill()'''


#keyword and positional arguments
#step1
'''def Details(id,name,mailid):
    id=10
    name="indu"
    mailid="i@gmail.com"
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")'''

#step2
'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=20,name="indumathi",mailid="in@gmail.com")
Details(id=30,name="meghana",mailid="m@gmail.com")'''
#step3
'''Details(40,"sowji","s@gmail.com")'''
#step4
'''Details("c@gmail.com",50,"chinni")'''
#step5
'''Details(mailid="p@gmail.com,id=60,name="pavan")'''


#default arguments
#step1
'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery("sugar",100)'''


#step2
'''def Grocery(item="rice",price=1500):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery()'''

#step3
'''def Grocery(item,price=200):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery("dhal")'''

#step4
'''def Grocery(item="ghee",price):
    #non def arg follows default arg
    print("item is %s" %item)
    print("price is %d" %price)
Grocery(500)'''


'''def Bakery(cakename="redvelvet",price=600,quantity=1):
    print("cakename is %s" %cakename)
    print("price is %d" %price)
    print("quantity is %d" %quantity)
Bakery()'''


#* arguments : it is used to unpack the elements
#list
'''a=[2,3,4,5,6,7,8]
print(a)
print(*a)
print(type(a))'''

#tuple
'''a=(2,3,4,5,6,7,8)
print(a)
print(*a)
print(type(a))'''

#set
'''a={2,3,4,5,6,7,8}
print(a)
print(*a)
print(type(a))'''

#dictionary
'''a={"year":2026,"month":4}
print(a)
print(*a)
print(type(a))'''

#string
'''a="codegnan"
print(a)
print(*a)'''

'''a,b,c=3,4,5
print(a)
print(b)
print(c)'''

'''a,b,c=2,3,4,5,6,7,8,9,10
print(a)
print(b)
print(c)'''#value error


'''a,b,*c=2,3,4,5,6,7,8,9,10
print(a)
print(b)
print(*c)'''

'''a,*b,c=2,3,4,5,6,7,8,9,10
print(a)
print(*b)
print(c)'''

'''a,b,c="python"
print(a)
print(b)
print(c)'''#value error

'''*a,b,c="python"
print(*a)
print(b)
print(c)'''


#variable length argument : variable length arguments are automatically stores in tuple and we use * arguments.
'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7)
b=[3,4,5,6,7,8]
check(*b)
c=(4,5,6,7,8)
check(*c)
d={8,9,10,11,12}
check(*d)
e={"name":"indu","year":2026}
check(*e)'''


'''def check1(*a):
    d=2#creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
check1()
check1(2,3,4,5,6,7)
check1(2,3,4.3,5,5.2)
check1(2,4,6,4.3,5.2,"indu",5+9j,True,False)'''


#kwargs(**)
'''def check(**a):
    print(a)
    print(type(a))
check()
d={"idnos":[10,20,30],
          "names":["lakshmi","meghana","devi"],
          "status":["p","a","p"]}
check(**d)'''


'''def check(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
check()
d={"idnos":[10,20,30],
          "names":["lakshmi","meghana","devi"],
          "status":["p","a","p"]}
check(**d)'''


#both * and  **usage
'''def final(*a,**b):
    d=3
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("key is",i)
        print("value is",j)
final()
data=(2,3,4,5,6.4,3.5)
final(*data)
details={"names":["ashika","jahnavi"],
         "places":["vij","hyd"]}
final(**details)
final(*data,**details)'''


#max(),min(),sum()
#max
'''print(max(4,6,8,9,10,11,12))'''

#min
'''print(min(2,4,5,6,7,8,9))'''

#sum
'''a=3,4,5,6,7,8
print(sum(a))'''

'''print(sum([4,5,6,7,87,8]))'''

                  




        
