all_list = list()
count_dict = {}
top3 = []
sortedId = []

def sortDict(dict):
    sortedId = []
    for i, value in enumerate(dict):
        modified = False
        for index, j in enumerate(sortedId):
            # print(sortedId)
            # print(dict[value])
            # print(dict[j])
            if (dict[value] > dict[j] and (not modified)):
                sortedId.insert(index, value)
                modified = True
                
        if(not modified):
            # print("added")
            sortedId.append(value)
    return sortedId


while True:
    id = input()
    if (id == ""):
        # print("break")
        break
    count_dict[int(id)] = 0
    all_list.append(int(id))

for id in all_list:
    count_dict[id] += 1

sortedList = sortDict(count_dict)

print("svar till uppgift 1 :" + str((sortedList[0]*sortedList[1]*sortedList[2])))
print("svar till uppgift 2 :" + str((sortedList[-1]*sortedList[-2]*sortedList[-3])))