from math import sqrt


def get_l(a,b):
    [x1,y1,z1]=a
    [x2,y2,z2]=b
    x1=int(x1)
    x2 = int(x2)
    y1 = int(y1)
    y2 = int(y2)
    z1 = int(z1)
    z2 = int(z2)
    l=sqrt(pow(x2-x1,2)+pow(y2-y1,2)+pow(z2-z1,2))
    return l
def get_circuits_by_id(circuits,id):
    for circuit in circuits:
        if id in circuit:
            return circuit
    return False

if __name__ == '__main__':
    file=open("res/day_8")
    sum=0
    boxes=[]
    circuits=[]
    #cabels=501
    pairs_max=10
    paths=[]
    for line in file:
        boxes.append(line.strip().split(","))
    for i,box in enumerate(boxes):
        circuits.append([i])
    for i1 in range(0,len(boxes)-1):
        for i2 in range(i1+1,len(boxes)):
            l=get_l(boxes[i1],boxes[i2])
            paths.append([l,i1,i2])
    paths=sorted(paths)
    pairs=0
###
    print("boxes [x,y,z] for every box")
    print(boxes)
    print()
    print("paths [distance,box_id_1,box_id_2] for every box id pair")
    print(paths)
    print()
    print("circuits [box_id_1,box_id_2...box_id_20] current circuits (start as one box circuit)")
    print(circuits)
    print()
    print()
###

    for path in paths:
        print("working with ", path)
        if len(circuits) == 1:
            break
        #if len(circuits) < 3:
            #print("!!!!!!", len(circuits))
            #print("me last?", path)
        if pairs >= pairs_max:
            break
        [l, i1, i2] = path
        new_circuit = [i1, i2]
        circ1 = get_circuits_by_id(circuits, i1)
        circ2 = get_circuits_by_id(circuits, i2)
        if circ1 == circ2:
            print("already together!")
            pairs+=1
            continue
        for circ in [circ1, circ2]:
            circuits.remove(circ)
            for c in circ:
                if c not in new_circuit:
                    new_circuit.append(c)
        circuits.append(new_circuit)
        print("new circuit formed", new_circuit)
        print("result circuits ", circuits)
        pairs += 1
    print(circuits)
    prod=1
    largest=[]
    for circ in circuits:
        largest.append(len(circ))
    largest=sorted(largest)
    resi1=661
    resi2=937
    #res=int(boxes[i1][0])*int(boxes[i2][0])
    #print(res)
    for i in range(1,4):
        print(largest[-i])
        prod=prod*largest[-i]
    print(prod)



