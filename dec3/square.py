def openTxt(fileName):
    grid = [[]]
    with open(fileName) as f:
        inputString = f.read()
        for char in inputString:
            if char == '\n':
                grid.append([])
            else:
                grid[-1].append(char)
    return grid

def findNumberOfRectangles(grid):
    count = 0
    for i, row in enumerate(grid):
        for j, tree in enumerate(row):
            if tree == '#':
                x_cord = j + 1 # start x search on next cord
                y_cord = i + 1 # start y search on next cord
                while (x_cord < len(row)):
                    if row[x_cord] == '#':
                        while (y_cord < len(grid)):
                            if grid[y_cord][j] == '#':
                                print("print triangle found")
                                count += 1
                            y_cord += 1
                    x_cord += 1
                    y_cord = i+1

    return count

def findNumberOfSquares(grid):
    count = 0
    for i, row in enumerate(grid):
        for j, tree in enumerate(row):
            if tree == '#':
                offset = 1 # start x search on next cord
                while (j + offset < len(row)):
                    if row[j + offset] == '#':
                        if (i+offset) >= len(grid):
                            print("out of bounds")
                        elif(grid[i+offset][j] == '#' and grid[i+offset][j+offset] =='#'):
                            count += 1
                    offset += 1

    return count

def findNumberOfRotadedSquares(grid):
    count = 0
    for i, row in enumerate(grid):
        for j, tree in enumerate(row):
            if tree == '#':
                x_offset = 1
                y_offset = 0
                #   print("row: " + str(i+y_offset) + " Col: " + str(j+x_offset))

                while(i + y_offset < len(grid)):
                    x_offset = 1
                    while(j + x_offset < len(row)):
                        if (grid[i + y_offset][j + x_offset] == '#'):
                            if ((i + x_offset) >= len(grid) or (j - y_offset) >= len(row) or (i + x_offset) < 0 or (j - y_offset) < 0):
                                pass#print("out of bounds")
                            elif grid[i + x_offset][j - y_offset] == '#':
                                #print("triangle found")

                                if ((i + x_offset + y_offset) >= len(grid) or (j - y_offset + x_offset) >= len(row) or (i + x_offset + y_offset) < 0 or (j - y_offset + x_offset) < 0):
                                    pass#print("out of bounds")
                                elif grid[i + x_offset + y_offset][j - y_offset + x_offset] == '#':
                                    
                                    print("square found")
                                    print("row: " + str(i) + " Col: " + str(j))
                                    print("row: " + str(i+y_offset) + " Col: " + str(j+x_offset))
                                    count+=1

                        
                        x_offset += 1
                    y_offset += 1
    return count


grid = openTxt("real.txt")
print(grid)
print(findNumberOfRotadedSquares(grid))
