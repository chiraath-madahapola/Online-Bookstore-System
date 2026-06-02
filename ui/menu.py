import sys
from controllers import ApplicationController

class ApplicationMenu:
    def __init__(self):
        self.controller = ApplicationController()
        self.is_staff = False

    def start(self):
        while True:
            if self.is_staff:
                self.staff_menu()
            elif self.controller.is_logged_in():
                self.user_menu()
            else:
                self.main_menu()

    def print_header(self, title: str):
        print(f"\n{'='*40}")
        print(f"{title.center(40)}")
        print(f"{'='*40}")

    def get_input(self, prompt: str, required: bool = True) -> str:
        while True:
            val = input(prompt).strip()
            if not val and required:
                print("[Error] Input cannot be empty. Please try again.")
            else:
                return val

    def get_int_input(self, prompt: str, min_val: int = None, max_val: int = None) -> int:
        while True:
            val_str = self.get_input(prompt)
            try:
                val = int(val_str)
                if min_val is not None and val < min_val:
                    print(f"[Error] Value must be at least {min_val}.")
                    continue
                if max_val is not None and val > max_val:
                    print(f"[Error] Value must be at most {max_val}.")
                    continue
                return val
            except ValueError:
                print("[Error] Invalid input. Please enter a valid whole number.")

    def main_menu(self):
        self.print_header("Library System - Main Menu")
        print("1. Browse / Search Catalogue")
        print("2. Login")
        print("3. Register")
        print("4. Staff Portal")
        print("5. Exit")
        
        choice = self.get_input("Select an option (1-5): ")
        
        if choice == '1':
            self.browse_catalogue()
        elif choice == '2':
            self.login()
        elif choice == '3':
            self.register()
        elif choice == '4':
            self.staff_portal()
        elif choice == '5':
            print("Thank you for using the Library System. Goodbye!")
            sys.exit(0)
        else:
            print("[Error] Invalid option. Please select a valid number from 1 to 5.")

    def user_menu(self):
        self.print_header(f"Welcome, {self.controller.current_user.name}")
        print("1. Browse / Search Catalogue")
        print("2. View Cart / Checkout")
        print("3. Logout")
        print("4. Exit")
        
        choice = self.get_input("Select an option (1-4): ")
        
        if choice == '1':
            self.browse_catalogue()
        elif choice == '2':
            self.view_cart()
        elif choice == '3':
            self.controller.logout()
            print("Logged out successfully.")
        elif choice == '4':
            print("Thank you for using the Library System. Goodbye!")
            sys.exit(0)
        else:
            print("[Error] Invalid option. Please select a valid number from 1 to 4.")

    def browse_catalogue(self):
        self.print_header("Catalogue")
        print("1. View all books")
        print("2. Search books by title or author")
        print("3. Go back")
        
        choice = self.get_input("Select an option: ")
        books = []
        if choice == '1':
            books = self.controller.get_all_books()
        elif choice == '2':
            query = self.get_input("Enter search query: ")
            books = self.controller.search_catalogue(query)
        elif choice == '3':
            return
        else:
            print("[Error] Invalid option.")
            return

        if not books:
            print("\nNo books found.")
            return

        while True:
            print("\n--- Book List ---")
            for idx, book in enumerate(books, 1):
                print(f"{idx}. {book.title} by {book.author} - ${book.price:.2f}")
            
            print("\nOptions:")
            print("[Number] - View book details")
            print("B - Go back")
            
            sel = self.get_input("Select a book or go back (e.g. 1 or B): ")
            if sel.lower() == 'b':
                break
                
            try:
                book_idx = int(sel) - 1
                if 0 <= book_idx < len(books):
                    self.view_book_details(books[book_idx])
                else:
                    print(f"[Error] Invalid book number. Please select a number between 1 and {len(books)}.")
            except ValueError:
                print("[Error] Please enter a valid number or 'B'.")

    def view_book_details(self, book):
        self.print_header("Book Details")
        print(f"Title: {book.title}")
        print(f"Author: {book.author}")
        print(f"Price: ${book.price:.2f}")
        print(f"Description: {book.description}")
        
        reviews = self.controller.get_reviews(book.id)
        if reviews:
            print("\n--- Reviews ---")
            for r in reviews:
                print(f"Rating: {r.rating}/5 - {r.comment}")
        else:
            print("\n[No reviews yet]")

        print("\nOptions:")
        if self.controller.is_logged_in():
            print("1. Add to Cart")
            print("2. Write a Review")
        print("3. Go back")
        
        choice = self.get_input("Select an option: ")
        
        if self.controller.is_logged_in():
            if choice == '1':
                qty = self.get_int_input(f"Enter quantity for '{book.title}': ", min_val=1)
                if self.controller.add_to_cart(book, qty):
                    print(f"Added {qty} of '{book.title}' to cart.")
                else:
                    print(f"[Error] Cannot add {qty} copies. Exceeds available stock or item is out of stock.")
            elif choice == '2':
                self.write_review(book.id)
            elif choice == '3':
                return
            else:
                print("[Error] Invalid option.")
        else:
            if choice == '3':
                return
            else:
                print("[Error] Invalid option. (You must be logged in to add to cart or review. Choose option 3 to go back.)")

    def view_cart(self):
        self.print_header("Shopping Cart")
        if not self.controller.cart:
            print("Your cart is empty.")
            return

        while True:
            if not self.controller.cart:
                print("Your cart is empty.")
                return
                
            print("\n--- Current Cart ---")
            total = 0
            for idx, item in enumerate(self.controller.cart, 1):
                subtotal = item.book.price * item.quantity
                total += subtotal
                print(f"{idx}. {item.book.title} (Qty: {item.quantity}) - Subtotal: ${subtotal:.2f}")
            print(f"Total: ${total:.2f}")

            print("\nOptions:")
            print("1. Checkout")
            print("2. Edit Quantity")
            print("3. Remove Item")
            print("4. Go back (Continue Shopping)")
            
            choice = self.get_input("Select an option: ")
            
            if choice == '1':
                self.print_header("Checkout")
                print(f"Total Amount to Pay: ${total:.2f}")
                confirm = self.get_input("Proceed with payment? (Y/N): ").upper()
                if confirm == 'Y':
                    print("\nProcessing payment...")
                    order = self.controller.checkout()
                    if order:
                        print("[Success] Payment has been processed successfully.")
                        print(f"Order {order.id} placed successfully! Thank you for your purchase.")
                        return
                    else:
                        print("[Error] Checkout failed. One or more items in your cart exceed available stock.")
                else:
                    print("Checkout cancelled.")
            elif choice == '2':
                idx_str = self.get_input("Enter item number to edit: ")
                try:
                    idx = int(idx_str) - 1
                    if 0 <= idx < len(self.controller.cart):
                        new_qty = self.get_int_input("Enter new quantity (0 to remove, or type current quantity if you changed your mind): ", min_val=0)
                        if self.controller.update_cart_quantity(idx, new_qty):
                            print("Cart updated.")
                        else:
                            print("[Error] Cannot update quantity. Exceeds available stock.")
                    else:
                        print("[Error] Invalid item number.")
                except ValueError:
                    print("[Error] Please enter a valid number.")
            elif choice == '3':
                idx_str = self.get_input("Enter item number to remove (or type anything else to cancel): ", required=False)
                try:
                    idx = int(idx_str) - 1
                    if 0 <= idx < len(self.controller.cart):
                        self.controller.update_cart_quantity(idx, 0)
                        print("Item removed.")
                    else:
                        print("Cancellation or invalid item number entered. No item removed.")
                except ValueError:
                    print("Cancellation or invalid item number entered. No item removed.")
            elif choice == '4':
                return
            else:
                print("[Error] Invalid option.")

    def login(self):
        self.print_header("Login")
        print("Type 'CANCEL' as username to go back.")
        username = self.get_input("Username: ")
        if username.upper() == 'CANCEL':
            return
            
        password = self.get_input("Password: ")
        
        if self.controller.login(username, password):
            print("Login successful!")
        else:
            print("[Error] Invalid username or password.")

    def register(self):
        self.print_header("Register")
        print("Type 'CANCEL' as Full Name to go back.")
        name = self.get_input("Full Name: ")
        if name.upper() == 'CANCEL':
            return
            
        username = self.get_input("Username: ")
        password = self.get_input("Password: ")
        
        if self.controller.register(username, password, name):
            print("Registration successful! You can now login.")
        else:
            print("[Error] Username already exists. Please choose a different username.")

    def write_review(self, book_id: str):
        self.print_header("Write Review")
        print("Note: You can change your mind and type 'CANCEL' in the comment to abort.")
        rating = self.get_int_input("Enter rating (1-5): ", min_val=1, max_val=5)
        comment = self.get_input("Enter your review comment: ")
        
        if comment.upper() == 'CANCEL':
            print("Review submission cancelled.")
            return
            
        confirm = self.get_input("Submit this review? (Y/N): ").upper()
        if confirm == 'Y':
            if self.controller.add_review(book_id, rating, comment):
                print("Review submitted successfully!")
            else:
                print("[Error] Could not submit review.")
        else:
            print("Review submission cancelled.")

    def staff_portal(self):
        self.print_header("Staff Portal")
        print("Type 'CANCEL' to go back.")
        password = self.get_input("Enter Staff Password: ")
        if password.upper() == 'CANCEL':
            return
        if password == "admin123":
            self.is_staff = True
            print("Staff authentication successful!")
        else:
            print("[Error] Invalid staff password.")

    def staff_menu(self):
        self.print_header("Library System - Staff Menu")
        print("1. View Inventory Dashboard")
        print("2. Log Goods Received")
        print("3. Logout Staff Mode")
        print("4. Exit")
        
        choice = self.get_input("Select an option (1-4): ")
        
        if choice == '1':
            self.view_inventory_dashboard()
        elif choice == '2':
            self.log_goods_received_ui()
        elif choice == '3':
            self.is_staff = False
            print("Staff logged out successfully.")
        elif choice == '4':
            print("Thank you for using the Library System. Goodbye!")
            sys.exit(0)
        else:
            print("[Error] Invalid option. Please select a valid number from 1 to 4.")

    def view_inventory_dashboard(self):
        self.print_header("Inventory Dashboard")
        books = self.controller.get_all_books()
        if not books:
            print("No books found in the inventory.")
            return
            
        print(f"{'ID':<5} | {'Title':<25} | {'Stock':<6} | {'Status':<15}")
        print("-" * 60)
        for b in books:
            status = ""
            if b.stock <= b.low_stock_threshold:
                status = "[LOW STOCK ALERT]"
            print(f"{b.id:<5} | {b.title[:25]:<25} | {b.stock:<6} | {status}")

    def log_goods_received_ui(self):
        self.print_header("Log Goods Received")
        print("Type 'CANCEL' at any prompt to abort.")
        
        query = self.get_input("Search for a book to update (by Title/Author): ")
        if query.upper() == 'CANCEL':
            return
            
        books = self.controller.search_catalogue(query)
        if not books:
            print("No books found matching the search query.")
            return
            
        print("\nMatching Books:")
        for idx, b in enumerate(books, 1):
            print(f"{idx}. {b.title} by {b.author} (Current Stock: {b.stock})")
            
        sel = self.get_input("\nSelect a book number: ")
        if sel.upper() == 'CANCEL':
            return
            
        try:
            idx = int(sel) - 1
            if 0 <= idx < len(books):
                selected_book = books[idx]
                qty_str = self.get_input(f"Enter quantity received for '{selected_book.title}': ")
                if qty_str.upper() == 'CANCEL':
                    return
                try:
                    qty = int(qty_str)
                    if qty <= 0:
                        print("[Error] Quantity must be a positive integer.")
                        return
                    if self.controller.log_goods_received(selected_book.id, qty):
                        print(f"[Success] Stock updated! '{selected_book.title}' now has {selected_book.stock + qty} copies.")
                    else:
                        print("[Error] Failed to update stock.")
                except ValueError:
                    print("[Error] Invalid input. Quantity must be a valid whole number.")
            else:
                print("[Error] Invalid selection. Number out of range.")
        except ValueError:
            print("[Error] Invalid input. Please enter a valid number.")
