my_library = []
my_wishlist = []
the_book = input("enter the name of a book you own:")
my_library.append(the_book)
the_book2 = input("enter the name of another book you own (press 'enter' to skip)")
if the_book2:
    my_library.append(the_book2)
    print(f"your library :\n{my_library}")
else:
    print(f"your library :\n{my_library}")

wish_book = input("enter the name of a book you wish to have in the future:")
my_wishlist.append(wish_book)
wish_book2 = input("enter the name of another book you wish to have (press 'enter' to skip)")
if wish_book2:
    my_wishlist.append(wish_book2)
    print(f"your wishlist : \n {my_wishlist}")
else:
    print(f"your wishlist : \n {my_wishlist}")
book_removed = input("enter the name of a book from your wishlist that you ve quired press enter to skip")
if book_removed:
    if book_removed in my_wishlist:
        my_wishlist.remove(book_removed)
        my_library.append(book_removed)
        print(f"updated library: {my_library}")
        print(f"updated wishlist: {my_wishlist}")
else:
    print("")
donate_book = input("enter the name of a book from your library you wish to donate (press enter ro skip)")
if donate_book:
    my_library.remove(donate_book)
    print(f"final library after donations: {my_library}")
else:
    print(f"final library after donations: {my_library}")