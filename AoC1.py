
input = 'test1.txt'
nums = {}

with open (input, 'r') as f:
    lines = f.readlines()
    for i in lines:
        i = i.strip()
        if i in nums.keys():
            nums[i] += 1
        else:
            nums[i] = 0

print(nums)

vals = list(nums.values())
print(vals)




# Kopia, nie widok
high = []
for i in range(3):
    high.append(max(vals))
    vals.remove(max(vals))
print(high)

res = 1
for i in nums:
    if nums[i] in high:
        res = res * nums[i]
print(res)       
