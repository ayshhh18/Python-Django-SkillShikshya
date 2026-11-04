#first solution with empty list only
 
duplicate_list = [3,1,3,2,1]
 
result_list = []
 
for element in duplicate_list:
    if element not in result_list:
        result_list.append(element)
 
print(result_list)