import sys

def main():
    temp = sys.stdin.read()

    num = int(temp)

    print(num, end=' ', flush=True)
    while num > 1:
        if num % 2 == 0:
            num //= 2
            print(num, end=' ', flush=True)
        else:
            num *= 3
            num += 1
            print(num, end=' ', flush=True)
    

if __name__ == "__main__":
    main()