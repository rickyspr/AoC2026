path = ['r','o','y','g','b','v'] # The loop the robot will take

realWay = "vyovgovvvvoyggryoorvgovggoovovvyrvyoooyvorygogorooovrygyvovyvyvyroyovyoyvyorggyygyryoryyvgoooyoovyygvvorvvovgrvrvyoyroogooyyvygyvrvvgvvyvvyvvvvyroyvrooyyvoooogoyrogvrrrryryyyoygvvyoryvvvvoroyooygyogvvoyrvgryyoooryvyyvvvyogovyovovrrrvoyvogovgoovvgvrroooovyyvryyyvvgyogvrovygyyrvrvgvoyovgvvovrgoooooyyoooyvvovvyryoovoyvgvgrgvrvyorrvovogvrrovyooovyyyyorgygroyggrovgvyyoovoyooorgoryvryvyyvrgygyoyyyogryygoyoyoyoyovogyoyvyyoovvogyrovygooyooyrvvyoyoyvogvorvyrvvvgovryrvvgyryooooyovoyoyvyvoygvrygoovvryyrovvyoyyygvvoyvyygvrygrrvyvvoryoyovvvoygvrogovoovgvvvrrygvvooryrvovrvorvoyvovvgvvrryvyryoygvoryvyyvyvyyygyogvogvyyggyryyvvovoorgrryyvoyryvvvrgyrovooyrvovooygvooyvyvyyvgvvorvyvrgvoorroyyryvygorvyrooygvrvrorrvrvoyyorovyoyyyvyvogvvrygvvrvgyvrgoyvorvvovoyorroorgovyovvyyvooyoroyovvyoogyyoyryygyvvvooyyoovyrgggggvgryyvvvvoovyvoryggvyvrvovygrvvvovyoyyroyoovovyoogvroyyovyovvyyoyogyvyrvyvroovovoyooyyvvyrvorvyyyovovvoorvoryyrorgyorogryyovyvyyryvvgogoooooovorvoyyvgyoyoyvvgyoyoyygvyyogrgvryvovyyvygooorryyvyyroygoo" # Our program for the robot

distance = 0
current = 0

for waypoint in realWay:
    step = False
    while not step:
        current +=1
        distance += 1
        if current == 6:
            current = 0
        print(current)
        if waypoint == path[current]:
            step = True

dictonary = {}
for i in path:
    dictonary[i] = 0
print(dictonary)
for i in realWay:
    dictonary[i]+=1
print(dictonary)

# print(distance)
        
totalDistance = 0
adding = 5

for i in range(5):
    if dictonary[path[5-i]] >= 1:
        totalDistance += adding
        adding = 5
        dictonary[path[5-i]] -= 1
    else:
        adding -= 1
print(totalDistance)
for i in dictonary:
    totalDistance += 6 * dictonary[i]
print(totalDistance)
