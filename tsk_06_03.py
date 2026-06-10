class OpenAddressingHashTable:
    def __init__(self, capacity=2048):
        self.capacity = capacity
        self.keys = [None] * capacity
        self.values = [None] * capacity
        self.tombstone = "<DELETED_MARKER>" 
        self.size = 0
        
    def _hash(self, key):
        h = 0
        p = 31
        for char in key:
            h = (h * p + ord(char)) % self.capacity
        return h
        
    def _resize(self):
        old_keys = self.keys
        old_values = self.values
        
        self.capacity *= 2
        self.keys = [None] * self.capacity
        self.values = [None] * self.capacity
        self.size = 0
        
        for k, v in zip(old_keys, old_values):
            if k is not None and k != self.tombstone:
                self.put(k, v)

    def put(self, key, value):
        if self.size >= self.capacity * 0.6:  
            self._resize()
            
        idx = self._hash(key)
        first_tombstone = -1

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                self.values[idx] = value
                return
            elif self.keys[idx] == self.tombstone and first_tombstone == -1:
                first_tombstone = idx
            idx = (idx + 1) % self.capacity

        if first_tombstone != -1:
            idx = first_tombstone

        self.keys[idx] = key
        self.values[idx] = value
        self.size += 1

    def get(self, key):
        idx = self._hash(key)
        initial_idx = idx
        
        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                return self.values[idx]
            idx = (idx + 1) % self.capacity
            if idx == initial_idx:
                break
        return None

    def remove(self, key):
        idx = self._hash(key)
        initial_idx = idx
        
        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                self.keys[idx] = self.tombstone
                self.values[idx] = None
                self.size -= 1
                return True
            idx = (idx + 1) % self.capacity
            if idx == initial_idx:
                break
        return False
        
    def get_all_keys(self):
        res = []
        for k in self.keys:
            if k is not None and k != self.tombstone:
                res.append(k)
        return res

catalog = None

def init():
    global catalog
    catalog = OpenAddressingHashTable()

def addBook(author, title):
    global catalog
    author_books = catalog.get(author)
    
    if author_books is None:
        author_books = OpenAddressingHashTable()
        catalog.put(author, author_books)
    
    author_books.put(title, True)

def find(author, title):
    global catalog
    author_books = catalog.get(author)
    if author_books is None:
        return False
    return author_books.get(title) is not None

def delete(author, title):
    global catalog
    author_books = catalog.get(author)
    if author_books is not None:
        author_books.remove(title)

def findByAuthor(author):
    global catalog
    author_books = catalog.get(author)
    if author_books is None:
        return []
    return author_books.get_all_keys()