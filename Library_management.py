from typing import Optional, List, Any

# Book Class
class Book:
    def __init__(self, isbn: str, title: str, author: str, year: int):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.year = year

    def __repr__(self):
        return f"Book({self.title}, {self.author}, {self.year})"

# Binary Search Tree Node
class BSTNode:
    def __init__(self, book: Book):
        self.book = book
        self.left: Optional[BSTNode] = None
        self.right: Optional[BSTNode] = None

# Binary Search Tree
class BookBST:
    def __init__(self):
        self.root: Optional[BSTNode] = None
        self.size = 0

    def insert(self, book: Book) -> None:
        def _insert(node, book):
            if node is None:
                return BSTNode(book)
            if book.title.lower() < node.book.title.lower():
                node.left = _insert(node.left, book)
            elif book.title.lower() > node.book.title.lower():
                node.right = _insert(node.right, book)
            else:
                node.book = book
            return node
        self.root = _insert(self.root, book)
        self.size += 1

    def find(self, title: str) -> Optional[Book]:
        node = self.root
        key = title.lower()
        while node:
            if key == node.book.title.lower():
                return node.book
            elif key < node.book.title.lower():
                node = node.left
            else:
                node = node.right
        return None

    def inorder(self) -> List[Book]:
        res = []
        def _inorder(node):
            if not node: return
            _inorder(node.left)
            res.append(node.book)
            _inorder(node.right)
        _inorder(self.root)
        return res

    def remove(self, title: str) -> bool:
        removed = False
        def _remove(node, key):
            nonlocal removed
            if not node:
                return None
            if key < node.book.title.lower():
                node.left = _remove(node.left, key)
            elif key > node.book.title.lower():
                node.right = _remove(node.right, key)
            else:
                removed = True
                if not node.left:
                    return node.right
                if not node.right:
                    return node.left
                succ = node.right
                while succ.left:
                    succ = succ.left
                node.book = succ.book
                node.right = _remove(node.right, succ.book.title.lower())
            return node
        self.root = _remove(self.root, title.lower())
        if removed:
            self.size -= 1
        return removed

# Hash Table (Separate Chaining)
class HashTable:
    def __init__(self, capacity=53):
        self.capacity = capacity
        self.table = [[] for _ in range(capacity)]
        self.count = 0

    def _hash(self, key: str) -> int:
        h = 0
        for ch in key:
            h = (31 * h + ord(ch)) % self.capacity
        return h

    def put(self, key: str, value: Any) -> None:
        idx = self._hash(key)
        bucket = self.table[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.count += 1

    def get(self, key: str) -> Any:
        idx = self._hash(key)
        bucket = self.table[idx]
        for k, v in bucket:
            if k == key:
                return v
        return None

    def remove(self, key: str) -> bool:
        idx = self._hash(key)
        bucket = self.table[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.count -= 1
                return True
        return False

    def keys(self):
        for bucket in self.table:
            for k, v in bucket:
                yield k

# Merge Sort
def merge_sort(items, key=lambda x: x):
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)
    i = j = 0
    merged = []
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

# Interactive Menu
def main_menu():
    catalog = BookBST()
    users = HashTable()
    while True:
        print("\n--- Library Menu ---")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Remove Book")
        print("4. List All Books")
        print("5. List Books Sorted by Year")
        print("6. Add User")
        print("7. View User Info")
        print("8. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            isbn = input("ISBN: ")
            title = input("Title: ")
            author = input("Author: ")
            year = int(input("Year: "))
            catalog.insert(Book(isbn, title, author, year))
            print(f"Book '{title}' added.")

        elif choice == "2":
            title = input("Enter book title to search: ")
            book = catalog.find(title)
            if book:
                print("Found:", book)
            else:
                print("Book not found.")

        elif choice == "3":
            title = input("Enter book title to remove: ")
            if catalog.remove(title):
                print(f"Book '{title}' removed.")
            else:
                print("Book not found.")

        elif choice == "4":
            books = catalog.inorder()
            if books:
                print("Books in catalog:")
                for b in books:
                    print(b)
            else:
                print("No books in catalog.")

        elif choice == "5":
            books = catalog.inorder()
            sorted_books = merge_sort(books, key=lambda b: b.year)
            print("Books sorted by year:")
            for b in sorted_books:
                print(b)

        elif choice == "6":
            user_id = input("User ID: ")
            name = input("Name: ")
            borrowed = int(input("Number of borrowed books: "))
            users.put(user_id, {"name": name, "borrowed": borrowed})
            print(f"User '{name}' added.")

        elif choice == "7":
            user_id = input("Enter User ID: ")
            user = users.get(user_id)
            if user:
                print(user)
            else:
                print("User not found.")

        elif choice == "8":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()
