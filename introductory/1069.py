import sys
from collections import Counter

def main():
    temp = (sys.stdin.readline())
   
   # ATTCGGGA
    max = 1
    new_max = 1

    for i in range(len(temp) -1, -1, -1):
        curr = temp[i]
        if i != 0:
            left = temp[i-1]
            if curr == left:
                max += 1
                print(max)
            else:
                new_max = 1
                print(new_max)
        else:
            if curr == temp[i+1]:
                max += 1
    
    print(max)



        
        
        
        

    

if __name__ == '__main__':
    main()