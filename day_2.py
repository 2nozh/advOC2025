def isInvalid(id_int):
    id=str(id_int)
    med=round(len(id)/2)
    if id[:med]==id[med:] or id[0]=="0":
        return True
    else:
        return False

def checkRepeats(seq,id):
    seq_len=len(seq)
    start=0
    end=seq_len
    checks=0
    while (end<=len(id)):
        if(id[start:end]!=seq):
            return False
        start+=seq_len
        end+=seq_len
        checks+=1
    if checks==len(id)/seq_len:
        return True
    else:
        return False
def isInvalid2(id_int):
    id = str(id_int)
    end=len(id)
    for end_seq in range(1,end):
        seq=id[:end_seq]
        if(checkRepeats(seq,id)):
            return True
    return False

def getInvalids(id1,id2):
    inv=[]
    for i in range(int(id1),int(id2)+1):
        if isInvalid2(i):
            inv.append(i)
    print(inv)
    return inv


if __name__ == '__main__':
    file=open("res/day_2")
    rows=[]
    sum=0
    for line in file:
        rows.extend(line.strip().split(","))
    for row in rows:
        [id1,id2]=row.split("-")
        print(id1,id2)
        inv=getInvalids(id1,id2)
        for i in inv:
            sum+=int(i)
    print(sum)