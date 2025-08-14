#task2.py
import sys

arg = sys.argv[1:]

def main():
    with open(arg[0],'r') as file:
        center =file.readline()
        radius = file.readline()
    cx,cy = tuple(map(int,center.split(sep=' ')))
    rx,ry = tuple(map(int,radius.split(sep=' ')))

    dots = []
    with open(arg[1],'r') as file:
        for line in file:
            dots.append((int(line.split(' ')[0]),int(line.split(' ')[1])))

    for dot in dots:
        if ((dot[0]-cx)/rx)**2+((dot[1]-cy)/ry)**2 < 1:
            print(1)
        elif ((dot[0]-cx)/rx)**2+((dot[1]-cy)/ry)**2 == 1:
            print(0)
        else:
            print(2)


if __name__ == "__main__":
    main()