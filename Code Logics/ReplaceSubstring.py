string = input("Enter String :")
str1 = input("Enter substring which replaced:")    #on string a one part select , then that part its replace
str2 = input("Enter substring wich str1 has to be replaced:") # just re-write the new string ....

string = string.replace(str1,str2)
print("String after replacement ! ")
print(string)


# Example for string “hello world”:
# Replacing “world” with “Python” results in “hello Python”.