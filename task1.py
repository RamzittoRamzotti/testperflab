#task1.py
import multiprocessing
import sys

arg = sys.argv[1:]

def cycled_list(queue: multiprocessing.Queue,task_id:int, l: list[int], m: int):
    path = []
    count = 0
    while True:
        path.append(l[count])
        count += m-1

        if count-len(l) == 0:
            break
        elif count > len(l)-1 and count!=len(l)-1:
            count = count - len(l)
        
    queue.put((task_id,path))

def main():
    queue = multiprocessing.Queue()
    n1, m1 = int(arg[0]), int(arg[1])
    l1=[]
    chars=input()
    for i in range(n1):
        l1.append(int(chars[i]))
    
    n2, m2 = int(arg[2]), int(arg[3])
    l2=[]
    chars=input()
    for i in range(n2):
        l2.append(int(chars[i]))

    process1 = multiprocessing.Process(target=cycled_list, args=(queue,1,l1, m1))
    process2 = multiprocessing.Process(target=cycled_list, args=(queue,2,l2, m2))
    processes = (process1, process2)
    process1.start()
    process2.start()

    results = []

    for _ in range(len(processes)):
        results.append(queue.get())

    for process in processes:
        process.join()

    results.sort(key=lambda x: x[0])
    output = [*results[0][1],*results[1][1]]
    print(''.join(map(str,output)))

if __name__ == "__main__":
    main()
