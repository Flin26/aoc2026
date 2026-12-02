
def task2():
    sequence = ['r','o','y','g','b','v'] #roygbv
    print("r")

    with open("list.txt") as file:
        fileio = file.read()
        stops = list(fileio)

        current_pos = 0
        total_pos = 0

        for stop in stops:
            dist = (sequence.index(stop) - current_pos) % len(sequence)
            current_pos = sequence.index(stop)
            if dist == 0:
                dist = len(sequence)
            total_pos += dist

        print("normal length")
        print(total_pos)

        
        countdict = {}
        for s in sequence:
            countdict[s] = 0

        for stop in stops:
            if stop in countdict:
                countdict[stop] += 1
            else:
                countdict[stop] = 1

        print(countdict)

        longestdist = 0
        for i in range(len(sequence)):
            print(countdict[sequence[len(sequence) - i - 1]])
            letter_count = countdict[sequence[len(sequence) - i - 1]]
            longestdist += letter_count * len(sequence)
        longestdist -= len(sequence) - 1 ## switching from letter costs one less

        print(longestdist)

task2()