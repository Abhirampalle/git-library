def add_book(book, filename="inventory.txt"):
    with open(filename, 'a') as f:
        f.write('|'.join(book) + '\n')

def search_book(keyword, filename="inventory.txt"):
    results = []
    with open(filename, 'r') as f:
        for line in f:
            if keyword.lower() in line.lower():
                results.append(line.strip())
    return results

def delete_book(isbn, filename="inventory.txt"):
    lines = []
    with open(filename, 'r') as f:
        lines = f.readlines()
    with open(filename, 'w') as f:
        for line in lines:
            if isbn not in line:
                f.write(line)

def generate_report(filename="inventory.txt"):
    with open(filename, 'r') as f:
        return f.readlines()
