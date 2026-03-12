import numpy as np
def get_area(a,b):
    [x1,y1]=[int(item) for item in a]
    [x2, y2] = [int(item) for item in b]
    return (max(x1,x2)+1-min(x1,x2))*(max(y1,y2)+1-min(y1,y2))

def get_rectangles(tiles):
    res=[]
    max=len(tiles)
    for i in range(0,max-1):
        for j in range(i+1,max):
            s=get_area(tiles[i],tiles[j])
            res.append([[i,j],s])
    return res
def visu(w,h,red):
    [horizontals, verticals] = get_sides(red_tiles)
    for y in range(0,h+1):
        for x in range(0,w+1):
            if [str(x),str(y)] in red:
                print("#",end="")
            else:
                if is_inside([x,y],horizontals,verticals):
                    print("X", end="")
                else:
                    print(".",end="")
        print("\n",end="")
def get_sides(tiles):
    horiz=[]
    vertic=[]
    l= len(tiles)
    for i in range(0, l - 1):
        for j in range(i + 1, l):
            [x1,y1]=[int(item) for item in tiles[i]]
            [x2,y2]=[int(item) for item in tiles[j]]
            if x1==x2:
                vertic.append([[x1,min(y1,y2)],[x2,max(y1,y2)]])
            elif y1==y2:
                horiz.append([[min(x1,x2),y1],[max(x1,x2),y2]])
    return [horiz,vertic]
def get_all_side_points(a,b):
    points=[]
    a=[int(item) for item in a]
    b=[int(item) for item in b]
    [x1,y1]=a
    [x2, y2]=b
    for x in [min(x1,x2),max(x1,x2)]:
        for y in range(min(y1,y2),max(y1,y2)+1):
            points.append([x,y])
    for y in [min(y1,y2),max(y1,y2)]:
        for x in range(min(x1, x2), max(x1, x2) + 1):
            points.append([x,y])
    return points

def every_point_inside(rec,horizontals,verticals):
    [[i, j], s] = rec
    #points = get_all_points(red_tiles[i], red_tiles[j])
    all_points = get_all_side_points(red_tiles[i], red_tiles[j])
    for point in all_points:
        if is_inside(point, horizontals, verticals):
            continue
        else:
            return False
    return True
def is_inside(point,horiz,vert):
    res=0
    #up
    [my_x,my_y]=point
    for line in horiz:
        [[x1,y1],[x2,y2]]=line
        if my_y>=y1 and x1<=my_x<=x2:
            res+=1
            break
    for line in horiz:
        [[x1,y1],[x2,y2]]=line
        if my_y<=y1 and x1<=my_x<=x2:
            res+=1
            break
    for line in vert:
        [[x1,y1],[x2,y2]]=line
        if my_x<=x1 and y1<=my_y<=y2:
            res+=1
            break
    for line in vert:
        [[x1,y1],[x2,y2]]=line
        if my_x>=x1 and y1<=my_y<=y2:
            res+=1
            break
    #print(res)
    if res>=4:
        return True
    else:
        return False
def get_all_points(a,b):
    points=[]
    a=[int(item) for item in a]
    b=[int(item) for item in b]
    [x1,y1]=a
    [x2, y2]=b
    points.append(a)
    points.append(b)
    points.append([x1,y2])
    points.append([x2, y1])
    return points
def is_rectangle_inside(rec,horizontals,verticals):
    [[i, j], s] = rec
    points = get_all_points(red_tiles[i], red_tiles[j])
    for point in points:
        if is_inside(point, horizontals, verticals):
            continue
        else:
            return False
    return True

if __name__ == '__main__':
    file=open("res/day_9")
    red_tiles=[]
    width=0
    height=0
    for line in file:
        red_tiles.append(line.strip().split(","))
        [x,y]=[int(i) for i in red_tiles[-1]]
        if x>width:
            width=x
        if y>height:
            height=y
    rectangles=get_rectangles(red_tiles)
    max_rec=[[],0]
    for rectangle in rectangles:
        [[i,j],s]=rectangle
        if s>max_rec[1]:
            max_rec=rectangle
    [horizontals,verticals]=get_sides(red_tiles)
    print(max_rec)
    max_rec_inside=[[],0]
    visu(width,height,red_tiles)
    is_inside([4,6],horizontals,verticals)
    candidates=[]
    for rectangle in rectangles:
        [[i, j], s] = rectangle
        if is_rectangle_inside(rectangle,horizontals,verticals):
            candidates.append(rectangle)
            if s >= max_rec_inside[1]:
                max_rec_inside = rectangle
    print("prev max",max_rec_inside)
    candidates=sorted(candidates,key=lambda x:x[1])
    for candidate in reversed(candidates):
        print("Candidate",candidate)
        if every_point_inside(candidate, horizontals, verticals):
            print("success!!!!!! ",candidate)
            break
        else:
            print("Candidate ", candidate," intersects, wrong!!!")



    #and



