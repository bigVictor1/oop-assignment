import operations

# Reset data for testing
operations.books = {}
operations.members = []
operations.genres = ('Fiction', 'Non-Fiction', 'Sci-Fi')

# Test 1: Add a book successfully
operations.add_book("123", "Harry Potter", "JK Rowling", "Fiction", 3)
assert "123" in operations.books, "Test 1 Failed: Book not added!"

# Test 2: Borrow when no copies left fails
operations.add_book("124", "1984", "George Orwell", "Non-Fiction", 0)
assert operations.borrow_book("124", 1) == "No copies available!", "Test 2 Failed: Should not allow borrowing!"

# Test 3: Add a member successfully
operations.add_member(1, "John Doe", "john@example.com")
assert any(m['member_id'] == 1 for m in operations.members), "Test 3 Failed: Member not added!"

# Test 4: Borrow with 3-book limit fails
operations.add_book("125", "Dune", "Frank Herbert", "Sci-Fi", 4)
operations.add_member(2, "Jane Smith", "jane@example.com")
operations.borrow_book("125", 2)
operations.borrow_book("125", 2)
operations.borrow_book("125", 2)
assert operations.borrow_book("125", 2) == "Member has reached the borrowing limit (3 books)!", "Test 4 Failed: Should respect 3-book limit!"

# Test 5: Return a book updates copies
operations.borrow_book("123", 1)
operations.return_book("123", 1)
assert operations.books["123"]["total_copies"] == 3, "Test 5 Failed: Copy count not updated after return!"

