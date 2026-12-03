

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


def task3():
    raw = ""
    with open("data.txt") as file:
        for line in file:
            raw += line
            
    data = raw.split("\n")
    for i, item in enumerate(data):
        data[i] = list(item)
    

    found_squares = 0
    for x, item in enumerate(data):
        for y, item2 in enumerate(item):
            if data[x][y] == "#":
                found_squares += getsquares(x,y,data)

    print(found_squares)

task3()