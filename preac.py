# n = int(input("Enter the number of terms: "))
# a, b = 0, 1

# if n <= 0:
#     print("Please enter a positive integer.")
# elif n == 1:
#     print(a)
# else:
#     print("Fibonacci sequence:")
#     print(a, end=" ")
#     for _ in range(2, n):
#         a, b = b, a + b
# #         print(a, end=" ")


# num =int(input("enter  the number"))
# sum_digits=0
# while num>0:
#     sum_digits += num% 10
#     num//=10
# print(f"sum of digits: {sum_digits}")
# f="apple"
# for fr in range(0, len(f), 2):
#     print(f[fr])
# for i in range(5):
#     for j in range(3):
#         print(f" i={i},j={j}")

# n=[1,2,3,4,5]
# s=[x**2 for x  in n]
# print(s)
# n=[1,2,3,4,5,6,7,8,9]
# total=0
# for no in n: 
#     total+=no
# print(total)

# for i in range (1,11):
#     if i % 2==0:
#         print(i)

# n=[4,7,3,8,2,9,5]
# mn=n[0]
# for num in n:
#     if num>mn:
#         mn=num
# print(mn)

# n=5
# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")


# for n in range(1,101):
#     is_prime=True
#     for i in range(2,n):
#         if n % i==0:
#             is_prime=False
#             break
#     if is_prime:
#         print(n)
# n=int(input("enter no of term:"))
# a,b=0,1 
# for i in range(n):
#     print(a, end=" ")
#     a,b=b,a+b
# n=int(input ('enter a nuber:'))
# factorial =1
# for i in range(1, n+1):
#     factorial*=i
# print(f"factorial of {n} is {factorial}")

# person={"name":"john","age":30,"city":"new york"}
# for key,value in  person.items():
#     print(f"{key}={value}")

# s =input("enter string: ")
# r=""
# for char in s:
#     r=char +r
    
# print(f"reversed string:{r}")
# n=int(input("enter a number:"))
# a,b=0,1
# for i in range(n):
#     print(a,end="")
#     a,b=b,a+b
# while True:
#     user_input=input("enter:")
#     if user_input=="exit":
#       print("out of loop")
#       break
#     print(f"you enterd:{user_input}")
# for num in range(15):
#     if num % 2 != 0:
#      continue
#     print(num)
# def info(name="user", age=25):
#     print(f"passed name is:{name} age is:{age}")
# info()
# info("alice",30)
# def sum_numbers(*args):
#     total = 0
#     for num in args:
#         total += num
#     return total

# result = sum_numbers(1, 2, 3, 4, 5)
# print(f"Sum: {result}")
# add=lambda x,y:x+y
# print(add(3,53))

# n=[1,2,3,4,5]
# s=[num for num in n if num % 2 == 0]
# print (s)

# names=["alice","bob","charlie","david"]
# ages=[25,30,35,40]
# pairs=[(name,age) for name,age in zip(names,ages)]
# print(pairs)
# m=(10,20,30,20,40,40)
# print(m.count(40))
# print(m.index (20))

# n=[1,3,4,4,6]
# s=10
# for num in n:
#     if num==s:
#         print("found")
#         break
# else:
#     print("not found")

# try:
#     n=10
#     m=100
#     result=n/m
# except ZeroDivisionError:
#     print("error:division by zero")
# else:
#     print(f"result:{result}")
# finally:
#     print("this wil execute regardless of exceptions")
# x = 10

# def change():
#     y = x + 5   
#     print(y)
# print(x)

# lines=["hellow world"]
# file=open("test.py","w")
# file.writelines(lines)  
# file.close()

# file=open("test.py","a")
# file.write("adding more content")
# file.close()

# with open ("test.py","r")as file:
#     content=file.read()
#     print(content)

# with open("C:\\Users\\Admin\\Downloads\\py_logo.jfif","rb")as file:
#     content=file.read()
#     print(content)
# add=lambda x,y :x+y
# print(add(3,5))

# data=[(1,5),(3,2),(2,4),(4,1)]
# sorted_data=sorted(data, key=lambda x:x[1])
# print(sorted_data)

# n=[1,2,3,4,5,6,7,8,9]
# e_n=list(filter(lambda x:x%2==0,n))
# print(e_n)

# n=[1,2,3,4,5]
# s=list(map(lambda x:x**2,n))
# print(s)

# p=[{"name":"john","age":30},
#    {"name":"alice","age":25},   
#    {"name":"charlie","age":35}]
# s=sorted(p, key=lambda  x:x ["age"])
# print(s)
# def find_dup(lst):
#     return list(set([x for x in lst if  lst.count(x) > 1]))
# print(find_dup([1, 2, 3, 4, 5, 2, 3, 6]))
# n=-5
# result=(lambda x: "positive" if x>0 else "negative")(n)
# print(result) 
# n=[1,52,3,34,5]
# s=list(map(lambda x:sorted(x),[n]))
# print(s)

# from functools import reduce
# n=[1,2,3,4,5]
# s=reduce(lambda x,y: x+y, n)
# print(s)

# def rev_str(s):
#     return s[::-1]
# print(rev_str("hello world"))
# def pali(s):
#     return s==s[::-1]
# print(pali("madam"))

# def find_dup(l):
#     return list(set([x for x in l if l.count(x) > 1]))
# print(find_dup([1, 2, 3, 4, 5, 2, 3, 6]))
# def char_count(s):
#     f = {}
#     for c in s:
#         f[c] = f.get(c, 0) + 1
#     return f
# print(char_count("hello world"))
# def char_feq(l):
#     f={}
#     for  x in l:
#         f[x]=f.get(x,0)+1
#         return f
# print(char_feq([1,2,3,4,5,2,3,6]))

# def sec_largest(l):
#     u=list(set(l))
#     u.sort()
#     return u[1]
# print(sec_largest([1,2,3,4,5,2,3,6]))
# def sec_uni(n):
#     u=list(set(n))
#     u.sort()
#     return u[1]
# print(sec_uni([1,2,3,4,5,2,3,6]))
# def is_anagram(s1, s2):
#     return sorted(s1) == sorted(s2)
# print(is_anagram("ram", "rama"))

# def is_anagram(s1, s2):
#     return sorted(s1) == sorted(s2)


# str1 = input("Enter first string: ")
# str2 = input("Enter second string: ")


# # str1 = str1.replace(" ", "").lower()
# # str2 = str2.replace(" ", "").lower()

# if is_anagram(str1, str2):
#     print("Yes, it is an Anagram ")
# else:
#     print("No, it is NOT an Anagram ")
# from collections import Counter
# def c (s):
#     return Counter(s) 
# print(c("hello world"))
# def flatten (lst):
#     result=[]
#     for item in lst:
#         if isinstance(item, list):
#             result.extend(flatten(item))
#         else:
#             result.append(item)
#     return result
# print(flatten([1, [2, 3], [4, [5, 6]], 7])) 
# def fizbuz(n):
#     ans=[]
#     for i in range(1,n+1):
#         if i%3==0 and i%5==0:
#             ans.append("fizzbuzz")
#         elif i%3==0:
#             ans.append("fizz")
#         elif i%5==0:
#             ans.append("buzz")
#         else: 
#             ans.append(str(i))
#     return ans
# print(fizbuz(15))
# def no(low,high):
#     return ((high+1)//2)-(low//2)
# print(no(1,4))
# def s_no(n):
#     ans=[]
#     for i in n:
#         c=0
#         for j in n:
#             if j<i:
#                 c+=1
#         ans.append(c)
#     return ans
# print(s_no([8,1,2,2,3]))
# n=34534
# sum=0
# while n>0:
#     r=n%10
#     sum+=r
   
#     n//=10
# print(sum)
# def kid(c,e):
#     m=max(c)
#     ans=[]
#     for i in c:
#         if(i+e)>=m:
#             ans.append(True)
#         else:
#             ans.append(i)
#     return ans
# print(kid([1,2,3,4],1))
#   return [(i+e)>=max(c) for i in c]
# # print(kid([1,2,3,4],1))
# def res(n,x):
#   if n==x:
#      return
#   print(n,end=" ")
#   res(n+1,x)
# res(1,5)
# def fst(n):
#     if n==0:
#         return 1
#     return n*fst(n-1)
# print(fst(5))
# def gib(n):
#     if n==0 or n==1:
#         return n
#     return gib(n-1) +gib(n-2)
# print(gib(4))
# def ispo(n):
#     if n==0:
#         return False
#     elif n==1:
#         return True
#     elif n%2!=0:
#         return False
#     return ispo(n//2)
# print(ispo(16))

# def one(a,b):
#     if b==0:
#         return a
#     return one(b,a%b)
# def two(a,b):
#     return a*b/one(a,b)
# print(one(15,50))
# print(two(15,50))

# def findpaower(x,n):
#     if n==0:
#         return 1
#     a=findpaower(x,n//2)
#     if n%2==0:
#         return a*a
#     else:
#         return a*a*x
# def p(x,n):
#     if n>=0:
#         return findpaower(x,n)
#     else :
#         1/findpaower(x,n*(-1))
# print(p(17,-7))

l=[1,2,4,5,6,4]
# l.insert(3,7)
# print(l)
# l.remove(4)
# print(l)

# l.pop (0)
# print(l)
# m=l
# m.append(4)
# print(l,id(l))
# print(m,id(m))
# t=("hii",123,True)
# # print(len(t))
# # print(type(t))
# # print(t.count(123))
# # print(t)
# l=list(t)
# print(l)

# s="        abc df       "
# print(list(s))
# s=s.strip(" ")
# print (s)

# l=['a','b','d']
# s="&".join(l)
# print(s)
# def run(num):
#     n=len(num)
#     ans=[]
#     ans.append(num[0])
#     for i in range(1,n):
#         x=ans[i-1]+num[i]
#         ans.append(x)
#     return ans
# num=[1,2,5]

# print(run(num))

# def rem(num):
#     n=len(num)
#     start=0
#     for i in  range(1,n):
#         if num[i]!=num[start]:
#             start+=1
#             num[start]=num[i]
#     return start+1            
# num=[1,23,3,3,4,6]
# print(rem(num))
# def sor_t(num):
#     n=len(num)
#     start=0
#     for i in range(n):
#         if num[i]%2==0:
#             temp=num[i]
#             num[i]=num[start]
#             num[start]=temp
#             start+=1
#     return num
# num=[10,4,3,2,1,7,7,7,8]
# print(sor_t(num))
            
# def m(price):
#     profit=0
#     n=len(price)
#     for i in range(n-1):
#         if price[i+1]>price[i]:
#             profit+=(price[i+1]-price[i])
#     return profit
# print(m([7,1,5,3,6,4]))

            
# def m(acc):
#     ans=0
#     for account in acc:
#         ans=max(ans,sum(account))
#     return ans

# print(m([[1,5,6],[3,2,6]]))


        
# def s(mat):
#     n=len(mat)
#     m=len(mat[0])
#     total=n*m
#     ans=[]
#     c=0
    
#     while c < total:
#         for i in range(colstart,colend+1):
#         ans.append(mat[rowstart[i]])
#         c+=1   

     
# def r(s):
#     i=0
#     j=len(s)-1
#     while i<j:
#         temp=s[i]
#         s[i]=s[j]
#         i+=1
#         j-=1
# print(r(["d","t"]))
   
   
# def r(s):
#     s=s.strip()
#     s=s.split()
#     s.reverse()
#     return" ".join(s)
# print(r("the sky is blue"))  
# s={12,4,6,7}
# s2={5,7,4,3}
# # print(s.union(s2))
# print(s&s2)


# d={1:"anu",2:"aman",3:"rahul",4:"yash"}
# dic=dict(abhi=1,aman=2)
# d[1]="pb"
# # # dic.pop("abhi")
# # del dic["aman"]

# print(dic)
# for key,value in d.items():
#     print(value,key)

# l=["abhi","aman","abhi","yash","rahul","yash"]
# freq={}
# for name in l:
#     if name not in freq:
#         freq[name]=1
#     else :
#         freq[name]+=1
# print(freq)
# lst=[1,2,3,4,5]
# m=lst[0]
# for i in lst:
#     if i > m:
#         m=i

# print(m)

# m=max(lst)
# print(m)
# t=(1,2,3,4,5)
# m=t[0]
# for i in t:
#     if i > m:
#         m=i
# print(m)

# l=[1,2,3,4,5]
# # c=l.count(3)
# # print(c)
# c=0
# for i in l:
#     if i==3:
#         c+=1
# print(c)


# l=[1,2,3,4,5]
# e=False
# for  i in l:
#     if i==3:
#         e=True
#         break
# print(e)
# l=[1,2,3,4,5]
# # t=tuple(l)
# # print(t)
# t=()
# for i in l:
#     t+=(i,)
# print(t)
# l=[[1,2,3],[4,5,5],[7,3,8,1]]
# f=[]
# for s in l:
#     for item in s:
#         f.append(item)
# # f=[item for s in l for item  in s]
# print(f)


# u=[]
# for i in l:
#     if i not in u:
#         u.append(i)
# print(u)   


# l=list(set(l))
# print(l)

# r=[]
# for i in range(len(l)-1,-1,-1):
#     r.append(l[i])
# print(r)
# from collections import Counter
# l=[5,7,9,2,1]
# l2=[4,6]
# i=False
# for i in range(len(l)-len(l2)+1):
#     if l[i:i+len(l2)]==l2:
#         i=True
#         break
# print(i)

# l = [1, 2, 3, 4]
# l2 = [2, 3]
# i= False
# for i in range(len(l) - len(l2) + 1):
#     if l[i:i + len(l2)] == l2:
#         i= True
#         break
# print(i)
# k=1
# r=[]
# for i in range(len(l)):
#     r.append(l[(i-k)%len(l)])
# print(r)
# s=sorted(set(l))[-2]
# print(s)

# f={}
# for i in l:
#     f[i]=f.get(i,0)+1
# m=max(f,key=f.get)
# print(m)
# # m=Counter(l)
# print(m)

# s=0
# for x in l:
#     if x%2==0:
#         s+=x
# print(s)



# s=sum(x for x in l if x%2==0)
# print(s)
# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[i]>l[j]:
#             l[i],l[j]   = l[j],l[i]
# print(l)
# l.sort()
# print(l)


# l=[1,2,3,4,5,5,4,3,6,7,7,6,4,4]
# l.sort()
# print(l)  

# def r(s):
#     rev=""
#     for i in s:
#         rev=i+rev
#     return rev
# print(r("hello world"))

   
        
        
# def is_p(s):
#     return s==s[::-1]

# print(is_p("adlda"))


# def is_p(s):
#     for i in range(len(s)//2):
#         if s[i] != s[len(s)-i-1]:
#             return False
#     return True
# print(is_p("madameeeeeeeeeeeeeeeeee"))

# def is_p(s):
#     for i in range(len(s)//2):
#         if s[i]!=s[len(s)-i-1]:
#             return False
#     return True
# print(is_p("asdfghjklkjhgfdsa"))


# def is_ang(s1,s2):
#     return sorted(s1)==sorted(s2)
# print(is_ang("ram","ram" 
# def is_ang(s1,s2):
#     return { char :s1.count(char) for char in s1}=={char: s2.count(char) for char in s2}
# print(is_ang("raama","raaam"))



# def fib(n):
#     a,b=0,1
#     for i in range(n):
#       print(a,end=" ")
#       a,b=b,a+b
# print(fib(10))


# def fib(n):
#     if n<=1:
#         return n
#     return fib(n-1)+fib(n-2)
# n=7
# print([fib(i) for i in range(n)])


# def fiv(n):
#     if n<=1:
#         return n
#     return fiv(n-1)+fiv(n-2)
# n=7 
# print([fiv(i) for i in range(n)])

# def is_prime(n):
#     return n>1 and all(n%i != 0 for i in range(2,int(n**0.5)+1))

# print(is_prime(17))


# def is_prime(n):
#     return n>1 and all(n%i !=0 for i in range(2,int(n**.5)+1))
# print(is_prime(17))


# def is_prime(n):
#     if n<=1:
#         return False
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True

# print(is_prime(17))

# def dup(l):
#    result=[]
#    for i in l:
#        if i not in result:
#            result.append(i)
#    return result
# print(dup([1,2,3,4,5,2,3,6]))



# from collections import Counter
# def c_f(l):
#     return Counter(l)
# print(c_f([1,2,3,4,5,2,3,6]))

# def c_f(l):
#     f={}
#     for i in l:
#         f[i]=f.get(i,0)+1
#     return f
# print(c_f([1,3,5,6,6,4,23,4,5,3,4,34,34,23,2,3]))


# def s_l(l):
#     n=list(set(l))
#     n.sort()
#     return n[-2] if len(n)> 1 else None
# print(s_l([1,2,3,4,5,2,3,6]))      

# def s_l(l):
#     n=list(set(l))
#     n.sort()
#     return n[-2] if len(n) > 1 else None
# print(s_l([1,2,3,4,5,2,3,6]))

def i_v(s):
    stack=[]
    m={')':'(',']':'[','}':'{'}
    for i in s:
        if i in m.values():
            stack.append(i)                                     
        elif i in m.keys():
            if stack ==[] or m[i]!=stack.pop():
                return False
    return not stack
print(i_v("(){}["))
