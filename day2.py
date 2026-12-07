#scope
# def show():
#  a=10
#  print(a)
# show()

# Global variable
# message = "abc"

# def show1():
#     print("wlc", message)

# show1()
# print("outside", message)



x = 10

def test():
    x = 99
    print("inside", x)

test()
print("outside", x)

#count 

count = 0

def add():
    global count
    count = count + 1

add()
add()
print(count)


#nested function
def outer():
    msg="hii raj"
    def inner():
        print(msg)
    inner()
outer()        