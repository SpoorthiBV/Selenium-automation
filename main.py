# This is a sample Python script.
# from builtins import function
# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


# def print_hi(name):
#     # Use a breakpoint in the code line below to debug your script.
#     print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
#
#
# # Press the green button in the gutter to run the script.
# if __name__ == '__main__':
#     print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
# text = 'automation testing'
# count = 0
# for char in text:
#  if char in ('a','e','i','o','u'):
#      count +=1
# print (count)
#
# text = eval(input('enter the text:'))
# print(text[::-1])

# number = eval(input('enter the number:'))
# if number % 2 == 0:
#     print('even')
# else:
#     print('odd')

# username = 'spoorthi'
# password = 'hello'
# user_name = eval(input('enter username: '))
# pass_word = eval(input('enter password: '))
# if user_name == username and password == pass_word:
#     print('login success')
# elif user_name == username and password != pass_word:
#     print('invalid password')
# elif user_name != username and password == pass_word:
#     print('invalid username')

# i=0
# while i<10:
#     i=i+1
#     print(i)

# num=0
# while num<=50:
#  if num%2!=0:
#     print(num)
#  num = num+1

# num = 0
# while num < 50:
#     if num % 2 == 0:
#         print(num)
#     num = num + 1

# num = 100
# while num>1:
#     print(num)
#     num = num -1

# i = 0
# total = 0
# while i<=10:
#     total = total+i
#     i+=1
# print(total)

# i = 0
# sum = 0
# while i<= 10:
#      sum += i
#      i += 1
# print(sum)

# num = 2
# i = 1
# while i<=10:
#     print(num,'x',i,'=',num*i)
#     i+=1

# num = 9876
# count = 0
# while num>0:
#     num = num//10
#     count += 1
# print(count)

# num = int(input("Enter a number: "))
# total = 0
#
# while num != 0:
#     total += num % 10
#     num = num // 10
#
# print(total)
#
# num = int(input("Enter a number: "))
# rev = 0
#
# while num > 0:
#     rem = num % 10
#     rev = rev * 10 + rem
#     num = num // 10
#
# print("Reversed number:", rev)
#
# num = int(input("Enter a number: "))
# temp = num
# rev = 0
#
# while num > 0:
#     rem = num % 10
#     rev = rev * 10 + rem
#     num = num // 10
# if temp == rev:
#     print("Palindrome")
# else:
#     print("Not a palindrome")


# num = input("enter no:")
# rev = 0
# temp = num
# while num > 0:
#     rem = num % 10
#     rev = rev * 10 + rem
#     num = num // 10
# if temp == rev:
#     print("the given num is paindrome")
# else:
#     print("the given num is not paindrome")

# num = int(input("enter number:"))
# fact = 1
# i = 1
# while i<= num:
#     fact = fact*i
#     i+=1
# print(fact)
#
# num = int(input("Enter a number: "))
# fact = 1
# i = 1
#
# while i <= num:
#     fact = fact * i
#     i += 1
#
# print("Factorial:", fact)
#
# num = int(input('Enter a number: '))
# count = 0
# while num>0:
#     rem = num%10
#     if rem == 5:
#        count = count + 1
#     num = num//10
#
# print(count)

# num = int(input("Enter a number: "))
# count = 0
#
# while num > 0:
#     rem = num % 10
#
#     if rem == 5:
#         count += 1
#
#     num = num // 10
#
# print("Digit 5 appears:", count, "times")


# num = int(input("enter number:"))
# product = 1
#
# while num > 0:
#     rem = num%10
#     product = rem*product
#     num = num//10
#
# print(product)

# num = int(input("Enter a number: "))
# small = 9
#
# while num > 0:
#     rem = num % 10
#
#     if rem < small:
#         small = rem
#
#     num = num // 10
#
# print("Smallest digit:", small)

# num = int(input("Enter a number: "))
# large = 0
#
# while num > 0:
#     rem = num % 10
#
#     if rem > large:
#         large = rem
#
#     num = num // 10
#
# print("Largest digit:", large)

# def printer(a,b):
#     print(a+b)
# printer(2,3)

# def greet(name):
#     print(f'Hello, {name} how are you?')
# greet("john")
# greet("spoorthi")

# def calling(first_name, last_name):
#     print(f'Hello {first_name} {last_name}')
# calling('spoorthi','vijaykumar')

# def test(nation,type="vip"):
#     if nation == 'india':
#         print("indian")
# test("india")

# def number(**args):
#     print(args)
# number(age= 8,height= 81,weight = 88)


# num = int(input("Enter a number: "))
# large = 0
# while num > 0:
#     rem = num % 10
#
#     if rem > large:
#         large = rem
#
#     num = num // 10
#
# print("Largest digit:", large)

# num = int(input("Enter a number: "))
#
# temp = num
# power = len(str(num))
# total = 0
#
# while num > 0:
#     rem = num % 10
#     total = total + rem ** power
#     num = num // 10
#
# if total == temp:
#     print("Armstrong number")
# else:
#     print("Not an Armstrong number")

# num = int(input("enter a number:"))
# temp = num
# power = len(str(num))
# total =0
# while num>0:
#     rem = num%10
#     total = total + rem**power
#     num = num//10
# if total== temp:
#     print("armstrong no")
# else:
#     print("not armstrong")

# n = int(input("Enter n: "))
#
# i = 1
#
# while i <= n:
#     if i % 3 == 0 and i % 5 == 0:
#         print(i)
#     i += 1

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
#
# while a != b:
#     if a > b:
#         a = a - b
#     else:
#         b = b - a
#
# print("GCD is:", a)

# def example(a,b):
#     print(a+b)
# example(3,4)

# def ex(a,b):
#     return (a-b)*2
# print(ex(2,3))
#
# def greet(name):
#     return f"Hello {name}"
# print(greet("Bob"))

# def main(name):
#     if type(name) == str:
#        return (f'{name} is correct')
#     else:
#        return (f'{name} is not correct')
# print(main("spoo"))

# def example(func):
#     def wrapper(*args, **kwargs):
#         print("hello")
#         func(*args, **kwargs)
#         print("bye")
#     return wrapper
# @example
# def span(age,height):
#     print(f'you are {age} years old and {height} inches tall')
# span(age = 10, height = 20)

# def sample_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("before calling")
#         func(*args, **kwargs)
#         print("after calling")
#     return wrapper
#
# @sample_decorator
# def spam(name,age):
#     print(f"{name} is {age} years old")
# # spam('spoo',8)
#
# @sample_decorator
# def spam2():
#     print(f'print spam2 function')
# spam2()

# from abc import ABC, abstractmethod
# class Train(ABC):
#     @abstractmethod
#     def seat1(self):
#         pass
#     @abstractmethod
#     def seat2(self):
#         pass
#
# class demo(Train):
#     def seat1(self):
#         print ("this is seat1")
#     def seat2(self):
#         print("this is seat2")
#
# ob = demo()
# ob.seat1()
# ob.seat2()

# comprehension

out =[]
for i in range(1,11):
    out += [i]
print(out)

var = [i for i in range(1,11)]
print(var)

out = []
for i in range(1,101):
    if i % 2 == 0:
        out += [i]
print(out)

var1 = [i for i in range(1,101) if i % 2 == 0]
print(var1)

#wap to take list and extract all int from list

# list1 = [56,78,"dffe",(6,9,0)]
# list2 = [i for i in list1 if type(i) == int]
# print(list2)
#
# a = ["hello",10,3.8,[1,2],3+5j]
# out = []
# for i in a:
#     if type(i) in [str,list,tuple,set,dict]:
#         out += [len(i)]
#     else:
#         out += [1]
# print(out)
#
# print([len(i) if type(i) in (str,list,tuple,set,dict) else 1 for i in a])

# a = 'python is very easy'
# out = []
#
# for i in a.split():
#     if len(out) % 2 == 0:
#         out += [(i, len(i))]
#     else:
#         out += [(i, i[::-1])]
#
# print(out)

# a = 'python is very easy'
# out = []
#
# for i in a.split():
#     if len(out) % 2 == 0:
#         out += [(i, len(i))]
#     else:
#         out += [(i, i[::-1])]
#
# print(out)

# a = {2,3,4,5,6,7}
# b ={}
# for i in a:
#     if i % 2 == 0:
#         else:
#         b += (print(i**3))

#
# set ={2,3,4,5,6}
# set1 = {(i**3) if i%2 ==0 else (i**2) for i in set }
# print(set1)
#
# import keyword
# print(keyword.kwlist)


# num = lambda a : a**2
# print(num(3))
#
# a = 9
# b =0
# c = a/b
# print(c)
#
# a = 10
# b = 100
#
# try:
#     print(a / b)
#
# except:
#     print("Cannot divide by zero")
#
# if a>b:
#     print(a)

# try:
#     num = int(input("Enter a number: "))
#     print(num)
# except ValueError:
#     print("please enter a number")

# result = lambda x:x**2
# print(result(10))

# def cube_of(num):
#     return num**3
# # print(cube_of(4))
# i=[10,20,30,45,67,89]
# result =list(map(cube_of,i))
# print(result)

result = lambda x: x**2
print(result(9))

result = lambda x:x


















































































































































