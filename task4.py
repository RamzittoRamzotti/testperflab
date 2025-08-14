#task4.py
import sys

arg = sys.argv[1:]
MAX = 20

def main():
    nums = []
    with open(arg[0],'r') as file:
        for line in file:
            nums.append(int(line))
    nums.sort()
    median = nums[len(nums)//2]
    count = sum([abs(num-median)for num in nums])
    if count > MAX:
        print('20 ходов недостаточно для приведения всех элементов массива к одному числу')
    else:
        print(count)
if __name__ == "__main__":
    main()