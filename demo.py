import operations

# Add books
print(operations.add_book("123", "Harry Potter", "JK Rowling", "Fiction", 3))
print(operations.add_book("124", "1984", "George Orwell", "Non-Fiction", 2))

# Add members
print(operations.add_member(1, "John Doe", "john@example.com"))
print(operations.add_member(2, "Jane Smith", "jane@example.com"))

# Borrow books
print(operations.borrow_book("123", 1))  # Should work
print(operations.borrow_book("124", 1))  # Should work
print(operations.borrow_book("124", 1))  # Error: No copies left

# Search for a book
print(operations.search_book("Harry"))

# Update a book
print(operations.update_book("123", title="Harry Potter Updated"))

# Return a book
print(operations.return_book("123", 1))  # Should work

# Delete a book
print(operations.delete_book("123"))  # Should work after return
print(operations.delete_book("125"))  # Error: Book not found

# Try to borrow with max limit
print(operations.borrow_book("123", 1))  # Should work
print(operations.borrow_book("124", 1))  # Should fail: 3 books limit