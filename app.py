# Cactus Bookstore - My first project

books = [
    {"title": "Things Fall Apart", "author": "Chinua Achebe", "price": 5000},
    {"title": "Purple Hibiscus", "author": "Chimamanda Adichie", "price": 4500},
    {"title": "The Alchemist", "author": "Paulo Coelho", "price": 6000},
]


def show_books():
    print("\n--- Our Books ---")
    for book in books:
        print(book["title"], "by", book["author"], "N", book["price"])


def start_shopping():
    total = 0
    print("\n--- Your Cart ---")
    while True:
        buy = input("which book you wan buy? (type 'done' to finish):")
        if buy.lower() == "done":
            break
        for book in books:
            if buy.lower() in book["title"].lower():
                print("Added:", book["title"], "N", book["price"])
                total += book["price"]
    return total


# Main program
print("Welcome to Cactus Bookstore")
show_books()

search = input("\nwhich book you dey find?")

total = start_shopping()

print("\nTotal to pay: N", total)
print("Thank you for shopping with Cactus!")
print("Thanks for visiting!")