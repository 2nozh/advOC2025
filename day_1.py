# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

def balance(num,rounds):
    max=100
    if num>=0 and num<max:
        return num,rounds
    elif num==max:
        return 0,rounds
    elif num<0:
        return balance(max+num,rounds+1)
    elif num>99:
        return balance(num-max,rounds+1)

def turn(start,direction,number,passes):
    result=start
    if start==0 and direction=='L':
        passes-=1
    if direction=='R':
        result+=number
    elif direction=='L':
        result-=number
    [result,rounds]=balance(result,0)
    if result==0:
        passes+=1
    passes+=rounds
    return result,passes



# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    file=open("res/day_1.txt")
    start=50
    res=0
    passes=0
    for line in file:
        print("command",line.strip())
        [start,passes]=turn(int(start),line[:1],int(line[1:]),passes)
        print(start)
        print(passes)
    print(passes)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
