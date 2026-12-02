
def task1():

    countdict = {}

    with open("list.txt") as file:
        for line in file:
            inline = line.rstrip()

            if inline in countdict:
                countdict[inline] += 1
            else:
                countdict[inline] = 1
        
    countdict = dict(sorted(countdict.items(), key=lambda item: item[1]))    

    running_count = 1
    for i in range(3):
        maxval = max(countdict, key=countdict.get)
        countdict.pop(maxval, None)
        running_count *= int(maxval)

    print(running_count)

task1()