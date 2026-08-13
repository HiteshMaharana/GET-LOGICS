lst = [1, 2, 2, 3, 1]
new_list = []

for i in lst:
    if i not in new_list:
        new_list.append(i)

print(new_list)

