# שאלה 1
# x = 10
# def show():
#    global x
#    x = 5
#    print("Inside:", x)
# show()
# print("Outside:", x)
# שאלה 2
# count = 0
# def add():
#    global count
#    count += 1
#    print(count)
# add()
# שאלה 3
# def outer():
#   msg = "Hello"
#   def inner():
#       print(msg)
#   inner()
# outer()
#print יכול לעבוד כי זה biild_it אבל עם היינו רוצים לשנות את המשתנה לא היה אפשר כי זה kocal