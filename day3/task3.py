import sys

def getsquares(xpos,ypos,data):

    offsets = list()

    for x in range(xpos + 1, len(data)):
        if data[x][ypos] == "#":
            offsets.append(x - xpos)
        
    found_squares = 0
    for o in offsets:
        try:
            if data[xpos][ypos] == "#" and data[xpos+o][ypos] == "#" and data[xpos][ypos+o] == "#" and data[xpos+o][ypos+o] == "#":
                found_squares += 1
        except IndexError as e:
            pass

    return found_squares

def getrotsquares(xpos,ypos,data):

    offsets_x = list()
    offsets_y = list()

    print(xpos,ypos)

    for x in range(xpos, len(data)):
        for y in range(ypos, len(data[0])):
            if data[x][y] == "#":
                offsets_x.append(x - xpos)
                offsets_y.append(y - ypos)
        
    found_squares = 0

    #print(offsets_x)
    #print(offsets_y)

    for i in range(len(offsets_x)):
        offx = offsets_x[i]
        offy = offsets_y[i]

        if offx == 0: # Checked to avoid couble counting
            continue

        try:
            if xpos-offy < 0: # also prevents counting fictional squares, bc -1 is not an indexerror 
                continue

            if data[xpos][ypos] == "#" and data[xpos+offx][ypos+offy] == "#" and data[xpos+offx-offy][ypos+offy+offx] == "#" and data[xpos-offy][ypos+offx] == "#":
                print("good",offx,offy)
                found_squares += 1
            else:
                print("bad",offx,offy)
        except IndexError as e:
            pass

    return found_squares

def task3():
    raw = ""
    print(sys.argv)
    with open(sys.argv[1]) as file:
        for line in file:
            raw += line
            
    data = raw.split("\n")
    for i, item in enumerate(data):
        data[i] = list(item)
    

    found_squares = 0
    for x, item in enumerate(data):
        for y, item2 in enumerate(item):
            if data[x][y] == "#":
                found_squares += getrotsquares(x,y,data)

    print(found_squares)

task3()