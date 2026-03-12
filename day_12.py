import itertools

import numpy as np
def draw(shape):
    for y,row in enumerate(shape):
        for x,column in enumerate(row):
            print(column,end="")
        print("\n",end="")
def get_map(w,l):
    map=[]
    for y in range(0,l):
        row=[]
        for x in range(0,w):
            row.append(".")
        map.append(row)
    return map
def place_shape(shape_id,start,map):
    shape=shapes[shape_id]
    [start_x,start_y]=start
    [x,y]=start
    for shape_row in shape:
        for shape_char in shape_row:
            if shape_char!=".":
                if map[y][x]==".":
                    map[y][x]=shape_char
                else:
                    return False
            x+=1
        y+=1
        x=start_x
    return map

def try_fit(map,shape_id,start):
    map = place_shape(shape_id, start, map)
    if map:
        return map
    else:
        return False
def try_fit_xy(map,id,w,l):
    for y in range(0, l - 2):
        for x in range(0, w - 2):
            new_map = try_fit(map, id, [x, y])
            if new_map:
                return map
    return False
def can_fit_shapes(map,shape_ids,w,l):
    #print("try",shape_ids)
    for id in shape_ids:
        new_map=try_fit_xy(map,id,w,l)
        if new_map:
            map=new_map
        else:
            return False
    return map
def can_fit(region):
    [size,shapes_needed]=region
    combination_variants=[]
    for id,count in enumerate(shapes_needed):
        for j in range(0,count):
            variant=[]
            for i in range(0,4):
                key=str(id)+str(i)
                variant.append(key)
            combination_variants.append(variant)
    width,length=size
    map=get_map(width,length)
    #draw(map)
    shape_ids=['40','42']
    map=can_fit_shapes(map.copy(),shape_ids,width,length)
    if map:
        #draw(map)
        return True
    else:
        return False
def get_shapes_rotated(shapes):
    shapes_rotated = dict()
    for key in shapes.keys():
        s=np.array(shapes[key])
        for i in range(0,4):
            new_key=str(key)+str(i)
            new_shape=np.rot90(s,k = i)
            shapes_rotated[new_key]=new_shape
    return shapes_rotated
def has_no_area(place):
    [box,shapes]=place
    area_place=box[0]*box[1]
    area=0
    for id,count in enumerate(shapes):
        area+=shape_areas[id]*count
    if area>area_place:
        return True
    else:
        return False
def can_easy_fit(region):
    [size,shapes_needed]=region
    width,length=size
    map=get_map(width,length)
    #draw(map)
    shape_ids=[]
    for count in shapes_needed:
        for i in range(0,count):
            shape_ids.append(6)
    map=can_fit_shapes(map.copy(),shape_ids,width,length)
    if map:
        #draw(map)
        return True
    else:
        return False
    return True
if __name__ == '__main__':
    file=open("res/day_12")
    global shapes
    global shape_areas
    places=[]
    shape = []
    shapes_initial=dict()
    shape_areas=dict()
    id=0
    for line in file:
        line=line.strip()
        if len(shapes_initial)<7:
            if len(line)==2:
                id=int(line.split(":")[0])
                shape=[]
            elif len(line)==3:
                row=[]
                for char in line:
                    row.append(char)
                shape.append(row)
            else:
                shapes_initial[id]=shape
        else:
            [size,presents]=line.split(":")
            size=[int(i) for i in size.split("x")]
            presents=[int(i) for i in presents.strip().split(" ")]
            places.append([size,presents])
    shapes=shapes_initial
    #shapes =get_shapes_rotated(shapes_initial)
    for key in shapes.keys():
        a=0
        for row in shapes[key]:
            for char in row:
                if char=="#":
                    a+=1
        shape_areas[key]=a
    print(shapes)
    print(shape_areas)
    for key in shapes.keys():
        print(key,":")
        draw(shapes[key])
    res=0
    places_questioned=[]
    for place in places:
        #print(place)
        if has_no_area(place):
            #print("has no enough area")
            continue
        elif can_easy_fit(place):
            #print("can fit!")
            res+=1
            continue
        else:
            print("!!!!!look",place)
        #if can_fit(place):
        #    res+=1
    print(res)
