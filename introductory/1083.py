import sys

def main():
    # first line is one number
    n = int(sys.stdin.readline())

    # second line is a string of nums
    nums = set(map(int, sys.stdin.readline().split()))

    # incrememnt through each number in set of nums
    for i in range(1, n + 1):
        # if current number is not in nums, print it, else nothing
        if i not in nums:
            print(i)
            return

if __name__ == '__main__':
    main()