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

def get_3_min(count: dict):
    min_3 = []
    count.pop('')
    for _ in range(3):
        min_count = min(count.items(), key=lambda x: x[1])
        count.pop(min_count[0])
        min_3.append(min_count)

    return min_3

min_3 = get_3_min(count)
print(min_3)
res = 1
for pair in min_3:
    res *= int(pair[0])

print(res)