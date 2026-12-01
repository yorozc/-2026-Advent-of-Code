count = {}

# get count of each id
with open('day1/input.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        line = line.strip("\n")
        if line not in count:
            count[line] = 1
        else:
            count[line] += 1

print(count)

def get_3_max(count: dict):
    max_3 = []
    for _ in range(3):
        max_count = max(count.items(), key=lambda x: x[1])
        count.pop(max_count[0])
        max_3.append(max_count)

    return max_3

# find max of values along with corresponding key and then remove it from dict
max_3 = get_3_max(count)
print(max_3)
res = 1
for pair in max_3:
    res *= int(pair[0])

print(res)
