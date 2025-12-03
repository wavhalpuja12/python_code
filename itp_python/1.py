class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
        print("hello1")

    def __str__(self):
        return f"{self.title} has {self.pages} pages"

    def __len__(self):
        return self.pages

book = Book("Python Magic", 350)
print(book)        # Output: Python Magic has 350 pages
print(len(book))   # Output: 350