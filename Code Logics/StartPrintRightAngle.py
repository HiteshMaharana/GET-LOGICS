# *
# **
# ***
# ****
# *****

# Pehele dekho ki itne number of rows chahiye then uske according loop chalao
# dekho ki jitne row hai utne hi * print ho ,
#like row 1 , *
#row 2 , **
#row 3 , ***
#row 4 , ****
#row 5 , *****

i=1
while i<5:
    j=1
    while j<=i:
        print('*',end='')
        j=j+1
    print()
    i=i+1


# # DRY RUN
# i=1
# while 1<5:                       # condition true
#     j=1
#     while 1<=1:                  # condition true
#         print('*',end='')         # print *
#         j=j+1                     # j = 1+1 = 2 , while 2<=1 ,          
#                                  #condition false so its come out of the loop and print the next line
#     print()                      # print new line
#     i=i+1                         # i = 1+1 = 2

# # again its go to the loop
# i=2
# while 2<5:                       # condition true
#     j=1
#     while 1<=2:                  # condition true
#         print('*',end='')         # print *
#         j=j+1                     # j = 1+1 = 2 , 
#                                 #now again j loop , j=2
#                                 # while 2<=2:                  # condition true
#                                 #     print('*',end='')         # print *
#                                 #    j=j+1                     # j = 2+1 = 3
#                                 #   while 3<=2:        # condition false 
#     print()                      # print new line
#     i=i+1                         # i = 2+1 = 3 , -> print  **

# # again its go to the loop
# i=3
# while 3<5:
#     j=1
#     while 1<=3:
#         print('*',end='')
#         j=j+1

#     #agian j loop
#     # j=2
#     # while 2<=3:
#     #     print('*',end='')
#     #     j=j+1
#     #again j loop
#     # j=3
#     # while 3<=3:
#     #     print('*',end='')
#     #     j=j+1             # j=3+1 = 4 , false


#     print()
#     i=i+1                 # i=3+1 = 4 , -> print ***
# this type its get the *