def includes(outrange,inrange):
    if inrange[0]>=outrange[0] and inrange[1]<=outrange[1]:
        return True
    else:
        return False
def not_intercepting(r1,r2):
    if r2[1]<r1[0] or r2[0]>r1[1]:
        return True
def is_intercepting(r1,r2):
    if r2[0]<r1[0] and r2[1]<=r1[1]:
        return [r2[0],r1[1]]
    elif r2[0]>=r1[0] and r2[1]>r1[1]:
        return [r1[0],r2[1]]
    elif r2[0]<r1[0] and r2[1]>r1[1]:
        return [r2[0], r2[1]]


def untangle(ranges):
    ranges_untang=[]
    ranges_untang.append(ranges[0])
    for rangee in ranges:
        print(rangee)
        if rangee==[131362732886229, 139045313257661]:
            print(rangee)
        not_found_intercepting=True
        for untang in ranges_untang:
            if includes(untang,rangee):
                not_found_intercepting=False
                break
            elif not not_intercepting(untang,rangee):
                not_found_intercepting=False
                new_range = is_intercepting(untang, rangee)
                ranges_untang.remove(untang)
                ranges_untang.append(new_range)
                break
        if not_found_intercepting:
            ranges_untang.append(rangee)
    return ranges_untang

def count_range(ranges_untang):
    res=0
    for r in ranges_untang:
        res+=r[1]-r[0]+1
    return res

if __name__ == '__main__':
    file=open("res/day_5")
    ranges_fresh=[]
    ingredients=[]
    res=0
    for line in file:
        item=line.split("-")
        if len(item)==2:
            ranges_fresh.append([int(item[0]),int(item[1].strip())])
        elif len(item)==1 and item[0]!="\n":
            ingredients.append(int(line.strip()))
    old=untangle(ranges_fresh)
    contin=True
    while contin:
        new=untangle(old)
        if old==new:
            contin=False
        else:
            old=new
            new=[]
    res=count_range(new)

    '''
    гтефтп [135406693629827, 136756337303456]
    [131362732886229, 139045313257661]
    n=0
        for i in ingredients:
        for rangee in ranges_fresh:
            if i in range(rangee[0],rangee[1]+1):
                res+=1
                break
        print(n)
        n+=1
    '''
    print(res)