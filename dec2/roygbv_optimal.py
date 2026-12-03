path, way, count = ['r','o','y','g','b','v'], ['r'] + list(open("realway.txt").read()), 0
#way.sort(key=lambda val: ['r', 'v', 'b', 'g', 'y', 'o'].index(val)) # Sort our way in the most opimal way, only for part 2
for i in range(len(way)-1): count += (path.index(way[i+1]) - path.index(way[i]))%6 if ((path.index(way[i+1]) - path.index(way[i])) % 6) > 0 else 6
print(count)