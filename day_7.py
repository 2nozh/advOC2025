import os
import time


def visu(rows):
    os.system('cls' if os.name == 'nt' else 'clear')
    ss=[]
    for y,row in enumerate(rows):
        for x,colomn in enumerate(row):
            if colomn==0:
                print(". ",end="")
            elif colomn>0:
                text=str(colomn)
                if len(text)<2:
                    text+=" "
                print(text,end="")
            elif colomn<0:
                print("^ ",end="")
        print("\n",end="")
    print()
    return ss
def try_move(s,new_loc,rows,new_ss):
    [x, y, value] = s
    if rows[new_loc[1]][new_loc[0]] == 0:
        rows[new_loc[1]][new_loc[0]] = value
        new_ss.append([new_loc[0], new_loc[1], value])
    elif rows[new_loc[1]][new_loc[0]] > 0:
        new_value = rows[new_loc[1]][new_loc[0]] + value
        new_ss.remove([new_loc[0], new_loc[1], rows[new_loc[1]][new_loc[0]]])
        rows[new_loc[1]][new_loc[0]] = new_value
        new_ss.append([new_loc[0], new_loc[1], new_value])
    return rows,new_ss

def move(rows,ss,split_count):
    new_ss=[]
    for s in ss:
        [x,y,value]=s
        new_loc=[x,y+1]
        if rows[new_loc[1]][new_loc[0]]==-1:
            left=[x-1,y+1]
            right=[x+1,y+1]
            try:
                [rows,new_ss]=try_move(s,left,rows,new_ss)
            except:
                print("except")
            try:
                [rows,new_ss]=try_move(s, right,rows, new_ss)
            except:
                print("except")
            split_count+=1
        else:
            [rows,new_ss]=try_move(s, new_loc, rows,new_ss)
    return [rows,new_ss,split_count]

if __name__ == '__main__':
    file=open("res/day_7")
    sum=0
    rows=[]
    for line in file:
        row=[]
        for char in line.strip():
            if char==".":
                row.append(0)
            elif char=="S":
                row.append(1)
            elif char=="^":
                row.append(-1)
        rows.append(row)
    visu(rows)
    contin=True
    split_count=0
    ss=[]
    ss.append([rows[0].index(1),0,1])
    while(contin):
        [rows,ss,split_count]=move(rows,ss,split_count)
        if rows[-1].count(0)<len(rows[-1]):
            break
        visu(rows)
        time.sleep(1)
        print(split_count)
    print()
    print(split_count)
    res=0
    for i in rows[-1]:
        if i>0:
            res+=i
    print(res)



