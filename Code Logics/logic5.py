#--------------------------- WAP to 'triple' all number in list using map --------------------------
# l=list(map(int,input("Enter number:").strip()))
# s=list(map(lambda x : x*3 , l))
# print(s)


#--------------- add 3 given lists using lambda and map -------------------------------
# l=list(eval(input("Enter 1st list:")))
# l2=list(eval(input("Enter 2nd list:")))
# l3=list(eval(input("Enter 3rd list:")))

# p=max(len(l),len(l2),len(l3))

# l+=[0] *(p-len(l))
# l2+=[0] *(p-len(l2))
# l3+=[0] *(p-len(l3))

# k=list(map(lambda x,y,z: x+y+z , l,l2,l3))
# print(k)





#------------------------------list contain the power of number , the corresponsding number in index of python map ---------------
# def power(x):
#     return x**l.index(x)

# l=list(eval(input("Enter the list:")))

# k=list(map(power,l))
# print(k)




#--------------------- convert uppercase -> lowercase & remove the duplicate letters , use map() --------------------------
# p = ' '   # global string, initially ek space hai (empty nahi hai)

# def duplicate(s):       # function jo har character pe chalega
#     global p            # global variable p use karne ke liye

#     s = s.lower()       # har character ko lowercase bana raha hai

#     if s not in p:      # check: kya ye character pehle aa chuka hai?
#         p = p + s       # agar nahi aaya -> p me add kar do
#         return s        # aur is character ko return karo
    
#     else:
#         return ''       # agar already hai -> empty string return

# # user input
# s = input("Enter string:")   # example: "AabBc"

# # map function har character pe duplicate() apply karega
# l = list(map(duplicate, s))  

# # result ko join karne ke liye empty string
# m = ''

# # list ke elements ko jodna
# for i in l:
#     m += i

# print("Final string:", m)




#------------------------- convert list of interger and tuple of interger in a list using map() ---------------------
# l=list(eval(input("Enter list:")))
# t=tuple(eval(input("Enter tuple:")))

# l.extend(list(t))
# k=list(map(lambda x: str(x),l))
# print(k)



#------------------- find ratio of +ve , -ve , zero in an array using map() --------------------
# p=0
# z=0
# x=0
# def fun(n):
#     global p
#     global z
#     global x

#     if n>0:
#         p+=1
#     elif n==0:
#         z+=1
#     else:
#         x+=1
    
# l=list(eval(input("Enter list:")))
# k=list(map(fun,l))

# print("Positive number ratio",p,":",len(l))
# print("zeros number ratio",z,len(l))
# print("negative number ratio",x,len(l))



#------------------------------------