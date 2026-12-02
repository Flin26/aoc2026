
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
    running_count_min = 1
    for i in range(3):
        maxval = max(countdict, key=countdict.get)
        minval = min(countdict, key=countdict.get)
        countdict.pop(maxval, None)
        countdict.pop(minval, None)
        running_count *= int(maxval)
        running_count_min *= int(minval)

    print(running_count)
    print(running_count_min)

task1()