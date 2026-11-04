#second solution with empty list and empty set only
duplicate_list = [3,1,3,2,1]
 
result_list = []
second_set = set()
 
for element in duplicate_list:
    if element not in second_set:
        second_set.add(element)
        result_list.append(element)
 
print(result_list)
print(second_set)