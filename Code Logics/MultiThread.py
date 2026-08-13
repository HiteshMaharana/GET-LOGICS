# import threading
# print(threading.current_thread().name)
# print(threading.current_thread().ident)

# from threading import Thread

# def display():
#     for i in range(5):
#         print("Child thread")

# #theread object
# t = Thread(target=display)  # target is a parameter which takes the function name
# t.start()  # start the thread

# #Arguments pass
# from threading import Thread

# def display(n,msg):
#     for i in range(n):
#         print(msg)

# f=Thread(target=display, args=(4,"jai sri ram")) # args is a parameter which takes the arguments in the form of tuple
# f.start()



# #--------- Thread using Method---------
# from threading import Thread

# class Example():
#     def display(self,n):
#         for i in range(5):
#             print("Jai Sri Ram")

# e=Example()
# t=Thread(target=e.display,args=(5,))  # args is a parameter which takes the arguments in the form of tuple
# t.start()



# #------------ sleep() and join() --------------
# #sleep()
# from threading import Thread
# from time import sleep
# def upload():
#     print("Uploding video on YouTube...")
#     sleep(3)
#     print("Video uploaded successfully")

# def notification():
#     print("Sending notification to subscribers...")


# t1=Thread(target=upload)
# t2=Thread(target=notification)
# t1.start()
# t2.start()

# for i in range(5):
#     print("Hello guys")


# #join() 
# from threading import Thread

# def display():
#     for i in range(5):
#         print("Child thread")

# def show():
#     for i in range(5):
#         print("Main thread")

# t1=Thread(target=display)
# t2=Thread(target=show)
# t1.start()
# t1.join()
# t2.start()

# for i in range(5):
#     print("Hello guys")



#----------- Deamon thread --------------
# from threading import *

# obj= current_thread()
# print("Current thread is: ",obj.daemon)


from threading import *

def display():
    print("This is a deamon thread")

t=Thread(target=display)
print("deamon nature of thread is :",t.daemon)
t.daemon =  True # to change the deamon thread nature
print("After change deamon nature of thread is :",t.daemon)
t.start()