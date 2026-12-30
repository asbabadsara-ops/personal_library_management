books = [
["دیوان حافظ", "حافظ شیرازی", 1390, 400, "خوانده‌شده"],
["گلستان سعدی", "سعدی شیرازی", 1258, 200, "خوانده‌شده"],
["بوستان سعدی", "سعدی شیرازی", 1257, 200, "خوانده‌شده"],
["چهره مرد هنرمند در جوانی", "James Joyce", 1916, 299, "نخوانده"],
["اولیس (Ulysses)", "James Joyce", 1922, 732, "نخوانده"],
["Python Crash Course", "Eric Matthes", 2023, 560, "در حال مطالعه"],
["Atomic Habits", "James Clear", 2018, 320, "خوانده‌شده"],
["The Alchemist", "Paulo Coelho", 1988, 208, "خوانده‌شده"],
["Deep Work", "Cal Newport", 2016, 304, "خوانده‌شده"]
]
recycle_bin=[]
recycle_bin.append(books[4])
books.pop(4)
for book in recycle_bin:
	books.append(book)
recycle_bin.clear()
print(len(books))
print(f"recycle bin is {recycle_bin}")
title_auther=[]
temporary_list=[]
for book in books:
	temporary_list.append(book[:])
	title_auther.append([book[0],book[1]])
temporary_tuple=tuple(temporary_list)

print(f"reverse title and auther list is {title_auther[::-1]}")
max_page = books[0][3]
max_paged = [books[0][0]]
for book in books[1:]:
    if book[3] > max_page:
        max_page = book[3]
        max_paged = []
        max_paged.append(book[0])
    elif book[3] == max_page:
        max_paged.append(book[0])
print(f"{', '.join(max_paged)} is the largest book with {max_page} pages")

min_page = books[0][3]
min_paged = [books[0][0]]
for book in books[1:]:
    if book[3] < min_page:
        min_page = book[3]
        min_paged = []
        min_paged.append(book[0])
    elif book[3] == min_page:
        min_paged.append(book[0])
print(f"{', '.join(min_paged)} are the smallest books with {min_page} pages")

unread_books = []
unread_books_pages = 0
read_books = []
read_books_pages = 0
in_read = []
in_read_pages = 0

for book in books:
    if book[4] == "نخوانده":
        unread_books.append(book)
        unread_books_pages =unread_books_pages + book[3]

    elif book[4] == "خوانده‌شده":
        read_books.append(book)
        read_books_pages = read_books_pages + book[3]

    elif book[4] == "در حال مطالعه":
        in_read.append(book)
        in_read_pages = in_read_pages + book[3]

print(f"we have {len(books)} books in total.")

for book in books:
    print(f"\nwe have these titles with these conditions:\ntitle: {book[0]}\t author: {book[1]}\t publish year: {book[2]}\t pages: {book[3]}\t status: {book[4]}")

print(f"\nwe have {len(in_read)} books in reading progress. with the titles: {', '.join([book[0] for book in in_read])} with the total of {in_read_pages} pages")

print(f"\nwe have {len(read_books)} read. with the titles: {', '.join([book[0] for book in read_books])} with the total of {read_books_pages} pages")

print(f"\nwe have {len(unread_books)} unread with the titles: {', '.join([book[0] for book in unread_books])} with the total of {unread_books_pages} pages")

total_pages = unread_books_pages + read_books_pages + in_read_pages

print(f"\nwe have {total_pages} pages in our library. ready to read")

frist_3_book=[]
second_3_book=[]
third_3_book=[]
for book in books[0:3]:
	frist_3_book.append([book[0],book[1]])
print(f"frist_3_books : {frist_3_book}")

for book in books[3:6]:
	second_3_book.append([book[0],book[1]])
print(f"second_3_books : {second_3_book}")

for book in books[6:]:
	third_3_book.append([book[0],book[1]])
print(f"third_3_books : {third_3_book}")
