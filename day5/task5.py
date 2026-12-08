import math
import re

class Operations:

    def multiply(cur_num, arg): # [*N] 
        return cur_num * arg
    
    def bksp(cur_num): # [bksp]
        return math.floor(cur_num / 10)

    def oct(cur_num): # [oct]
        return int(str(oct(cur_num))[2:])

    def divide(cur_num, arg): # [/N]
        return int(cur_num / arg)

    def append(cur_num, arg): # [N]
        if cur_num == 0:
            return arg
        return int(str(cur_num)+str(arg))

    def replace(cur_num, arg1, arg2): #[N->M]
        return int(str(cur_num).replace(str(arg1),str(arg2)))
    
    def parse(cur_num, operation):
        regex = re.search(r"\[\*([0-9])\]",operation) # [*N] 
        if regex and regex.group(1):
            return Operations.multiply(cur_num,int(regex.group(1)))

        regex = re.search(r"\[bksp\]",operation) # [bksp]
        if regex:
            return Operations.bksp(cur_num)
        
        regex = re.search(r"\[oct\]",operation) # [oct]
        if regex:
            return Operations.oct(cur_num)

        regex = re.search(r"\[\/([0-9])\]",operation) # [*N] 
        if regex and regex.group(1):
            return Operations.divide(cur_num,int(regex.group(1)))

        regex = re.search(r"\[([0-9])\]",operation) # [N] 
        if regex and regex.group(1):
            return Operations.append(cur_num,int(regex.group(1)))

        regex = re.search(r"\[([0-9])\-\>([0-9])\]",operation) # [N->M] 
        if regex and regex.group(1) and regex.group(2):
            return Operations.replace(cur_num,int(regex.group(1)),int(regex.group(2)))

        print(operation)

def task5():
    input_val = "[*9] [bksp] [oct] [/2] [9] [0->1] [*7] [5] [1->9]"
    #input_val = "[9] [*9] [/2] [1->9] [oct] [bksp]"

    instructions = input_val.split(" ")

    num = 0
    for n in instructions:
        num = Operations.parse(num,n)
    print(num)
    #return


    print(instructions)

    obtained_numbers = []

    num = 0
    for x in instructions:
        for y in instructions:
            for z in instructions:
                num2 = Operations.parse(num,x)
                num2 = Operations.parse(num2,y)
                num2 = Operations.parse(num2,z)

                if num2 not in obtained_numbers:
                    obtained_numbers.append(num2)

    print(obtained_numbers)
    result = 0
    for n in obtained_numbers:
        result += n

    
    print("res=",result) # 5316 to low

task5()