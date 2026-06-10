import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    numbers = map(int, input_data[1:])
    
    table_size = 200003
    table = [None] * table_size
    unique_count = 0
    
    for num in numbers:
        idx = num % table_size
        while table[idx] is not None:
            if table[idx] == num:
                break
            idx = (idx + 1) % table_size
        else:
            table[idx] = num
            unique_count += 1
            
    print(unique_count)

if __name__ == "__main__":
    solve()