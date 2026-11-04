import time

duplicate_list = []

for i in range(1, 10000):
    duplicate_list.append(i)

for i in range(5000, 10000):
    duplicate_list.append(i)

start_time = time.perf_counter()

seen = set()
duplicate_set = set()

for i in duplicate_list:
    if i in seen:
        duplicate_set.add(i)
    else:
        seen.add(i)

end_time = time.perf_counter()

print("Duplicate numbers:", duplicate_set)
print("Time taken:", end_time - start_time, "seconds")
