import sys
import re

def get_hash(s, table_size):
    h = 0
    p = 31
    for char in s:
        h = (h * p + ord(char)) % table_size
    return h

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    m = int(input_data[1])
    
    table_size = 3001 
    table = [None] * table_size
    
    current_idx = 2
    for _ in range(n):
        word = input_data[current_idx].lower()
        current_idx += 1
        
        h = get_hash(word, table_size)
        while table[h] is not None:
            if table[h][0] == word:
                break
            h = (h + 1) % table_size
        else:
            table[h] = [word, False]

    text = " ".join(input_data[current_idx:])
    essay_words = re.findall(r'[a-zA-Z]+', text)
    
    all_words_known = True
    
    for word in essay_words:
        word = word.lower()
        h = get_hash(word, table_size)
        found = False
        
        while table[h] is not None:
            if table[h][0] == word:
                table[h][1] = True
                found = True
                break
            h = (h + 1) % table_size
        
        if not found:
            all_words_known = False

    if not all_words_known:
        print("Some words from the text are unknown.")
        return

    all_used = True
    for entry in table:
        if entry is not None and entry[1] == False:
            all_used = False
            break
            
    if all_used:
        print("Everything is going to be OK.")
    else:
        print("The usage of the vocabulary is not perfect.")

if __name__ == "__main__":
    solve()