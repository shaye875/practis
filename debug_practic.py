#שאלה 14
# items = [1, 2, 3, 4, 5]
# for i  in range(len(items)):
#     if items[i] % 2 == 0:
#        items.remove(items[i])
#     if i == len(items)-1:
#         break
# print(items)
# שאלה 15
# a = [1, 4, 9]
# b = [2, 3, 6, 8]
# i, j = 0, 0
# merged = []
# while i < len(a) and j < len(b):
#     if a[i] < b[j]:
#       merged.append(a[i])
#       i += 1
#     else:
#       merged.append(b[j])
#       j += 1
# i = -1
# while a or b:
#     if a[i] not in merged:
#         merged.append(a.pop(i))
#     elif b[i] not in merged:
#         merged.append(b.pop(i))
#     else:
#         break
#     i-=1
#
# print(merged)
# שאלה 16
# import logging
# logging.basicConfig()
# שאלה 17
# for i in range(3):
#     j = 0
#     j += 1
# שאלה 18
# name = "Avi"
# print(f"User: {name}")
# שאלה 19
# data = [10, 20, 30, 40]
# total = 0
# for i in range(len(data)):
#     total += data[i]
# print("Total:", total) # Why is 40 missing?