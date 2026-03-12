import functools
import os
import time

import colorama
import colorist
def get_near(x,y):
    arr=[]
    for i in range(-1,2):
        for j in range(-1,2):
            if [i,j]!=[0,0]:
                arr.append([x+i,y+j])
    return arr
def can_reach(scroll,n,scrolls):
    [x,y]=scroll
    near=get_near(x,y)
    sum=0
    for item in near:
        if item in scrolls:
            sum+=1
    if sum<=n:
        return True
    else:
        return False
def next_color(color):
    coef=25
    next_color=color+coef
    if next_color>255:
        next_color=coef
    return next_color
def visualise(iteration,scrolls,size,mem,colors,color,toremove):
    os.system('cls' if os.name == 'nt' else 'clear')
    color=next_color(color)
    for y in range(0,size[1]):
        for x in range(0,size[0]):
            scroll=[x,y]
            '''
            if scroll in mem:
                print(f"{colorist.ColorRGB(colors[mem.index(scroll)], 0, 255)}@",end='')
                continue
            if scroll in toremove:
                print(f"{colorist.ColorRGB(color, 0, 255)}@", end='')
                mem.append([x, y])
                colors.append(color)
                continue
            '''
            if scroll in scrolls:
                print(f"{colorist.ColorRGB(255, 255, 255)}@",end='')
                continue
               # print(colorama.Fore.GREEN + "@", end="")
            else:
                print(colorama.Fore.WHITE + ".", end="")
                continue
        print("\n",end="")
    return mem,colors,color

if __name__ == '__main__':
    file=open("res/day_4")
    scrolls=[]
    for y,line in enumerate(file):
        for x,character in enumerate(line):
            if character=="@":
                scrolls.append([x,y])
    print(x,y)
    sum=0
    n=3
    toremove=[]
    contin=True
    mem=[]
    colors=[]
    coef=1
    itr=0
    while contin:
        for scroll in scrolls:
            if can_reach(scroll,n,scrolls):
                toremove.append(scroll)
        if len(toremove)<1:
            contin=False
        else:
            for rem in toremove:
                scrolls.remove(rem)
                sum+=1
            #print(len(toremove))
            [mem, colors, coef] = visualise(itr, scrolls, [x + 1, y + 1], mem, colors, coef, toremove)
            toremove=[]
            itr+=1
    print(sum)