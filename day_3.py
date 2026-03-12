import re

def get_first_id(bank,max,exceptions,start):
    pattern = re.compile(str(max))
    finds = pattern.search(bank)
    while finds:
        candidate_idx=finds.start()+start
        candidate=[max,candidate_idx]
        if candidate not in exceptions:
            return candidate
        finds = pattern.search(bank, finds.start() + 1)
    return False

def find_max_except(bank,exceptions,start):
    bank_num = []
    for digit in bank:
        bank_num.append(int(digit))
    bank_sort=sorted(bank_num)
    res=False
    for max in reversed(bank_sort):
        res=get_first_id(bank,max,exceptions,start)
        if res!=False:
            return res
    return res
def get_largest(bank,digits):
    result=[]
    fails=[]
    start_idx=0
    while len(result)<digits:
        for pos in range(0,digits):
            exclude=[]
            for fail in fails:
                if fail[:-1]==result:
                    exclude.append(fail[-1])
            digit=find_max_except(bank[start_idx:],result+exclude,start_idx)
            if digit:
                result.append(digit)
                start_idx=digit[1]+1
            else:
                fails.append(result)
                result=[]
                start_idx=0
                break
    res=''
    for item in result:
        res+=str(item[0])
    return int(res)
'''
    first=find_max_except(bank,[],False,0)
    max_res=0
    pattern = re.compile(str(first))
    finds = pattern.search(bank)
    while finds:
        second=find_max_except(bank,[first],True,finds.start())
        res=int(str(first)+str(second))
        #res=int(bank[finds.start()]+bank[finds.start()+1])
        if res>max_res:
            max_res=res
        finds = pattern.search(bank, finds.start() + 1)
    return max_res
'''

'''
def get_largest(bank):
    max=0
    for idx1 in range(0,len(bank)):
        for idx2 in range(idx1+1,len(bank)):
            for idx3 in range(idx2 + 1, len(bank)):
                for idx4 in range(idx3 + 1, len(bank)):
                    for idx5 in range(idx4 + 1, len(bank)):
                        for idx6 in range(idx5 + 1, len(bank)):
                            for idx7 in range(idx6 + 1, len(bank)):
                                for idx8 in range(idx7 + 1, len(bank)):
                                    for idx9 in range(idx8 + 1, len(bank)):
                                        for idx10 in range(idx9 + 1, len(bank)):
                                            for idx11 in range(idx10 + 1, len(bank)):
                                                for idx12 in range(idx11 + 1, len(bank)):
                                                    res=int(str(bank[idx1])+str(bank[idx2])+str(bank[idx3])+str(bank[idx4])+str(bank[idx5])+str(bank[idx6])+str(bank[idx7])+str(bank[idx8])+str(bank[idx9])+str(bank[idx10])+str(bank[idx11])+str(bank[idx12]))
                                                    if res>max:
                                                        max=res
    return max
'''

if __name__ == '__main__':
    file=open("res/day_3")
    rows=[]
    sum=0
    i=0
    digits=12
    for bank in file:
        j=get_largest(bank.strip(),digits)
        print(i,j)
        i+=1
        sum+=j
    print(sum)