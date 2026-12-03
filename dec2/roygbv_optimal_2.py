path, way, count = ['r','o','y','g','b','v'], ['r'] + list(open("realway.txt").read()), 0 # Set up our path, as wel as witch nodes we should visit
way.sort(key=lambda val: ['r', 'v', 'b', 'g', 'y', 'o'].index(val)) # Sort our way in the most opimal way
for i in range(len(way)-1): count += (path.index(way[i+1]) - path.index(way[i]))%6 if ((path.index(way[i+1]) - path.index(way[i])) % 6) > 0 else 6
print(count)