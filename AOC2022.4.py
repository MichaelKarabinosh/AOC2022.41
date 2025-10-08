with open('Input', 'r') as file:
    lines = file.readlines()

def create_list(n1, n2):
    string = "|"
    while n1 < n2 + 1:
        string += str(n1) + "|"
        n1 += 1
    return string

count = 0
for line in lines:
    pairs = line.split(",")
    pair1 = pairs[0]
    pairs1 = pair1.split("-")
    pairs11 = int(pairs1[0])
    pairs12 = int(pairs1[1])
    pair2 = pairs[1]
    pairs2 = pair2.split("-")
    pairs21 = int(pairs2[0])
    pairs22 = int(pairs2[1])

    if create_list(pairs11, pairs12) in create_list(pairs21, pairs22):
        count += 1
        print(pairs11, pairs12, pairs21, pairs22)
    if create_list(pairs21, pairs22) in create_list(pairs11, pairs12):
        print(pairs11, pairs12, pairs21, pairs22)
        count +=1
print(count)
print(create_list(2,6))
print(create_list(4,8))
