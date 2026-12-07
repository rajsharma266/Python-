# #scope
# # def show():
# #  a=10
# #  print(a)
# # show()

# # Global variable
# # message = "abc"

# # def show1():
# #     print("wlc", message)

# # show1()
# # print("outside", message)


# x = 10

# def test():
#     x = 99
#     print("inside", x)

# test()
# print("outside", x)

# #count 

# count = 0

# def add():
#     global count
#     count = count + 1

# add()
# add()
# print(count)


# #nested function
# def outer():
#     msg="hii raj"
#     def inner():
#         print(msg)
#     inner()
# outer()        


# # non local
# def outer():
#     count=0
#     def inner():
#         nonlocal count
#         count+=1
#         print("inner",count)
#     inner()
#     inner()
#     print("outer",count)
# outer()        


# LEGB Rule

# x = "global"

# def outer():
#     x = "enclosing"

#     def inner():
    
#         x = "local"
#         print(x)

#     inner()

# outer()
# print(x)

# 1
# n = 1

# def f():
#     global n
#     n += 1

# #2
# f()
# print(n)

# def f():
#     y = 5
#     print(y)

# f()

# #3
# def outer():
#     z = 1

#     def inner():
#         nonlocal z
#         z += 1

#     inner()
#     print(z)

# outer()

# #4

# a = 10

# def f():
#     print(a)

# f()

#easy
a=5 
def f():
    a=10
    print(a)
f()
print(a)    

#medium

total = 0

def add(n):
    global total
    total = total + n

add(5)
print(total)

#hard

def outer():
    n = 1

    def inner():
        nonlocal n
        n=n*3
    inner()
    inner()
    return n

print(outer())