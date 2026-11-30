# string="this Is A Brand New Day"
#
#
# # print(string.capitalize())
# #
# # print(string.swapcase())
# # string2=string.swapcase()
# #
# print(string.isalpha())
#
# #
# # print(string)
# # print(string2)
# # s="['Python','Java']"

# l1=[10,20,30,40]
# l2=[100,200.30,10+10j,False,["List",'Hello','World']]
# # get = l1[-1]
# # print(get)
# #
# # print(type(l1))
# # print(list())
# # # print(l2[-1][1][0])
# # print(dir(list))
# l1.append(80)
# print(l1)
# l1.extend([88,90,9])
# print(l1)
# l1.reverse()
# print(l1)
# # print(dir(l1))
# # test = l1[::-1]
# # print(test)
# l1.sort()
# print(l1)

# t1={10,20,30,40}
# t2={100,200.30,10+10j,False,("List",'Hello','World')}
# t3 = list(t2)
# print(t3)
# print(t3[-1])

# d={'Mobile_Phones':['apple','samsung','Moto','Oppo'],'age':[24,57,69,45,34]}
# # print(d['Mobile_Phones'])
# # d['Mobile_Phones'] = [1,2,3]
# # d['Mobile_Phones'].append(4)
# # print(d['Mobile_Phones'])
# # print(type(d))
# # print(dict())
# # print(d.keys())
# # print(d.values())
# # print(d.items())
# # print(dir(dict))
# # print(d.pop('age'))
# # print(d)
# d['Mobile_Phones'].remove("Oppo")
# print(d)


# age = [45,67,89,50]
# for i in age:
#  if i>=50:
#   print(i)

# age = eval(input("Enter your age: "))
# if age >= 18:
#     print("You can vote")
# else:
#     print("You can not vote")

# available_toys = ['car','jeep','jet','bike']
# required_toys = eval(input("Please enter your required toy: "))
# if required_toys in available_toys:
#     print(f'we can deliver {required_toys} toy')
# else:
#     print('Sorry, we dont have that toy')

# height = eval(input("enter your height in centimeters: "))
# if height >= 100:
#     print(f'the height {height} is eligible for volleyball')
# elif height >= 90:
#     print(f'the height {height} is eligible for throwball')
# elif height >= 80:
#     print(f'the height {height} is eligible for football')
# else:
#     print(f'the height {height} is not eligible for any sport')
#
# data = eval(input('Enter your data:'))
# if type(data) == int:
#     if data %2 == 0:
#         if data % 5 == 0:
#             print(f'{data} is even and divisible by 5')
#         else:
#             print(f'{data} is even and not divisible by 5')
#     else:
#         print(f'{data} is odd and not divisible by 5')
# elif type(data) == float:
#     if data % 2 == 0:
#         print(f'{data} is even')
#     else:
#         print(f'{data} is odd')
# else:
#     print(f'{data} is not a integer or float')
#     print(type(data))

# i=2
# while i <= 10:
#     print(i)
#     i=i+1

# i = 1
# sum = 0
# while i <= 10:
#     sum+=1
#     i+=1
# print(sum)


# i = 1
# sum = 0
# while i<=10:
#     sum = sum+i
#     i = i+1
# print(sum)


i = 1
sum = 0
while i<=10:
    sum = sum+i
    i+=1
print(sum)




















