def do_oper(operation,nums):
    res=int(nums[0])
    if operation=="+":
        for num in nums[1:]:
            res+=int(num)
    if operation=="-":
        for num in nums[1:]:
            res-=int(num)
    if operation=="*":
        for num in nums[1:]:
            res*=int(num)
    if operation=="/":
        for num in nums[1:]:
            res=res/int(num)
    return res

def process(initial,seq):
    print(initial)
    res = []
    for i in range(seq-2,-1,-1):
        number=''
        for num in reversed(initial):
            number+=num[i]
        myres=number.replace(" ","")
        if myres!="":
            res.append(int(myres))
    print(res)
    return res
if __name__ == '__main__':
    file=open("res/day_6")
    rows=[]
    sum=0
    for line in file:
        rows.append(line)
    oper=[]
    numbers=[]
    seqs=[]
    l=3748
    for row in reversed(rows):
        if oper==[]:
            oper=list(filter(None,row.split(" ")))
            seq=0
            cur_oper=oper[1]
            for char in row[1:]:
                if char==cur_oper:
                    seqs.append(seq+1)
                    try:
                        cur_oper=oper[len(seqs)+1]
                    except:break
                    seq=0
                else:
                    seq+=1
            seqs.append(3)
        else:
            #num_row=list(filter(None,row.strip().split(" ")))
            row=row.replace("\n","")
            while len(row)<l:
                row+=" "
            #count=len(list(filter(None,row.strip().split(" "))))
            end=seqs[0]
            start=0
            if numbers==[]:
                while end <= len(row)+1:
                    numbers.append([row[start:end-1]])
                    start=end
                    try:
                        seq=seqs[len(numbers)]
                        end += seq
                    except:
                        break

            else:
                i = 0
                seq_idx=0
                while end <= len(row)+1:
                    numbers[i].append(row[start:end-1])
                    i+=1
                    start=end
                    try:
                        seq_idx+=1
                        seq = seqs[seq_idx]
                        end += seq
                    except:
                        break
                #for num in num_row:
                #    numbers.append([num])
            #else:
                #i=0
                #for num in num_row:
                 #   numbers[i].append(num)
                 #   i+=1
    new_numbers=[]
    print(numbers)
    seq_idx=0
    for num_set in numbers:
        new_numbers.append(process(num_set,seqs[seq_idx]))
        seq_idx+=1
    print(new_numbers)
    for i,operation in enumerate(oper):
        sum+=do_oper(operation,new_numbers[i])
    print(sum)

