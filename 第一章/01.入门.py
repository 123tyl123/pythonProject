# x = int(input("Please enter an integer: "))
#
# if x < 0:
#     x = 0
#     print('Negative changed to zero')
# elif x == 0:
#     print('Zero')
# elif x == 1:
#     print('Single')
# else:
#     print('More')

# words=['cat','dog','sheep']
# for w in words:
#     print(w,len(w))

# users={'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}
# for (user,status) in users.copy().items():
#     if status=='inactive':
#         del users[user]
# print(users)
#
# active_use={}
# for user,status in users.items():
#     if status=='active':
#         active_use[user]=status
#
# print(active_use)

# for i in range(5):
#     print(i)
#
# list(range(5,10))
# print(list(range(5,10,3)))

# a=['mm','hh','a','liter','lamb']
# for i in range(len(a)):
#     print(i,a[i])
#
# a=1
# b=2
# c=3
# c,a,b=a,b,c
# print(a,b,c)

# msg='\thello\n \"hiaho\"'
# print("hhhaaaa %s" % msg)
# a='nihaoa'
# print(f"dajiah,woshi{a}")

# num1=int(input( )

# day=int(input())
# match day:
#     case 1:
#         print('111')
#     case 2:
#         print('222')
#     case 3:
#         print('3333')
#     case _:
#         print('4444')
#
# i=0
# while i<5:
#     print(i)
#     i=i+1
# else:
#     print('over')

msg='message'
for i in msg:
    print(i)
else:
    print('over ')