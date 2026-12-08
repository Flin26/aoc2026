
from itertools import product
import sys

def isvalid(inst, code):

    instp = 0

    for c in range(len(code)):
        #print(inst[instp],"=",code[c])
        if not (inst[instp] == code[c] or code[c] == "?"):
            return False
        instp = (instp + 1) % len(inst)
    return True

def sequence(xs):
    n = 1
    while True:
        yield from (product(xs, repeat=n))
        n += 1

def task4():

    count = 0

    print(sys.argv)
    with open(sys.argv[1]) as file:
        for line in file:
            data = line.rstrip()

            charsfound = []

            for c in data:
                if c != "?":
                    charsfound.append(c)
            if len(charsfound) == 0:
                count = count + 1
                print("?","is valid")
                continue

            #print(charsfound)

            chars = ''.join(charsfound)
            perms = sequence(chars)

            for _ in range(100000000000):
                 check = ''.join(next(perms))
                 if isvalid(check,data):
                     print(check,"is valid")
                     count = count + len(check)
                     break

        print(count)
        # 4135 low
        # 8135 low

def task42():

    count = 0
    data = ""

    print(sys.argv)
    with open(sys.argv[1]) as file:
        for line in file:
            data = data + line.rstrip()

        print(data)
        charsfound = []

        for c in data:
            if c != "?" and c not in charsfound:
                charsfound.append(c)
        if len(charsfound) == 0:
            count = count + 1
            print("?","is valid")

        print(charsfound)

        chars = ''.join(charsfound)
        perms = sequence(chars)

        for _ in range(100000000000):
                check = ''.join(next(perms))
                print("check:",check)
                if isvalid(check,data):
                    print(check,"is valid")
                    count = count + len(check)
                    break

        print(count)


task42()