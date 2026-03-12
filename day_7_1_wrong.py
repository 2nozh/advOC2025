import os
import time


def visu(rows):
    os.system('cls' if os.name == 'nt' else 'clear')
    s=[]
    ss=[]
    for y,row in enumerate(rows):
        for x,colomn in enumerate(row):
            if colomn=="S":
                s=[x,y]
                ss.append(s)
            print(colomn,end="")
        print("\n",end="")
    print()
    return ss
def move(rows,ss,split_count):
    for s in ss:
        new_loc=[s[0],s[1]+1]
        if rows[new_loc[1]][new_loc[0]] == ".":
            rows[s[1]][s[0]]="."
            rows[new_loc[1]][new_loc[0]]="S"
        if rows[new_loc[1]][new_loc[0]]=="^":
            rows[s[1]][s[0]] = "."
            try:
                rows[new_loc[1]][new_loc[0]-1] = "S"
            except:
                split_count-=1
                print("except")
            try:
                rows[new_loc[1]][new_loc[0]+1] = "S"
            except:
                split_count-=1
                print("except")
            split_count+=1
    return [rows,split_count]

if __name__ == '__main__':
    file=open("res/day_7")
    sum=0
    rows=[]
    for line in file:
        row=[]
        for char in line.strip():
            row.append(char)
        rows.append(row)
    ss=visu(rows)
    contin=True
    split_count=0
    while(contin):
        time.sleep(1)
        [rows,split_count]=move(rows,ss,split_count)
        if "S"in rows[-1]:
            break
        ss=visu(rows)
        print(split_count)
    print()
    print(split_count)