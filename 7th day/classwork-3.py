point = (4,7)

x,y = point
print(x,y)

days = ('mon', 'tue', 'mon', 'wed')

print(days.count('mon'))
print(days.index('wed'))
print(days.index('mon'))


nums = (3,9,1)
low = nums[0]
high = nums[0]
print(nums)

for i in nums:
    if i < low:
        low = i
    elif i > high:
        high = i

print('highest:', high)
print('lowest:', low)
