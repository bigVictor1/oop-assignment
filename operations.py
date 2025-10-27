books = {}
members = []
genres = ('Fiction', 'Non-Fiction', 'Sci-Fi',)


def add_book(ISBN, title, author, genre, total_copies):
    if ISBN in books:
        return "Book already exists!"
    if genre not in genres:
        return "Invalid genre!"
    if total_copies < 0:
        return "Total copies cannot be negative!"
    books[ISBN] = {"title": title, "author": author, "genre": genre, "total_copies": total_copies}
    return "Book added successfully!"

def add_member(member_id, name, email):
    for member in members:
        if member['member_id'] == member_id:
            return "Member ID already exists!"
    members.append({'member_id': member_id, 'name': name, 'email': email, 'borrowed_books': []})
    return "Member added successfully!"

def search_book(keyword):
    results = []
    for ISBN, details in books.items():
        if keyword.lower() in details['title'].lower() or keyword.lower() in details['author'].lower():
            results.append({"ISBN": ISBN, "title": details['title'], "author": details['author'], "genre": details['genre'], "total_copies": details['total_copies']})
    return results if results else "No books found!"

def update_book(ISBN, **details):
    if ISBN not in books:
        return "Book not found!"
    if 'genre' in details and details['genre'] not in genres:
        return "Invalid genre!"
    if 'total_copies' in details and details['total_copies'] < 0:
        return "Total copies cannot be negative!"
    books[ISBN].update(details)
    return "Book updated successfully!"

def delete_book(ISBN):
    if ISBN not in books:
        return "Book not found!"
    for member in members:
        if ISBN in member['borrowed_books']:
            return "Cannot delete: Book is borrowed!"
    del books[ISBN]
    return "Book deleted successfully!"

def borrow_book(ISBN, member_id):
    if ISBN not in books:
        return "Book not found!"
    if books[ISBN]['total_copies'] <= 0:
        return "No copies available!"
    member = next((m for m in members if m['member_id'] == member_id), None)
    if not member:
        return "Member not found!"
    if len(member['borrowed_books']) >= 3:
        return "Member has reached the borrowing limit (3 books)!"
    member['borrowed_books'].append(ISBN)
    books[ISBN]['total_copies'] -= 1
    return "Book borrowed successfully!"

def return_book(ISBN, member_id):
    if ISBN not in books:
        return "Book not found!"
    member = next((m for m in members if m['member_id'] == member_id), None)
    if not member:
        return "Member not found!"
    if ISBN not in member['borrowed_books']:
        return "Member did not borrow this book!"
    member['borrowed_books'].remove(ISBN)
    books[ISBN]['total_copies'] += 1
    return "Book returned successfully!"



