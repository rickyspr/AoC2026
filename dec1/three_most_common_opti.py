indata = {x: 0 for x in (open("indata.txt", "r").read().splitlines())}
for x in open("indata.txt", "r").read().splitlines(): indata[x] += 1
count = 1
for x in sorted(indata.items(), key=lambda item: item[1])[:3]: count *= int(x[0])
print(count)