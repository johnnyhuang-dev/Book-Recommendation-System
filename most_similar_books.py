from recsys import similarity

# Do not change this function.  You must use this function.
def format_similar_message(source_book_title, 
                           most_similar_title, 
                           similarity_score):
    """Function to produce a properly formatted string for output most similar book."""
    result = f'People who liked {source_book_title}, ' + \
             f'also liked {most_similar_title}. (Score = {similarity_score:.3f})'
    return result

def get_ratings(num_books, num_users):
    matrix = []

    for book in range(num_books):
        matrix.append([0]*num_users)

    ratefile = open("ratings.txt", "r")
    for user in range(num_users):
        for book in range(num_books):
            book_rate = ratefile.readline()
            while "User" in book_rate:
                book_rate = ratefile.readline()
            matrix[book][user] = int(book_rate)
    ratefile.close()

    return matrix

def get_titles(num_books):
    titles = []
    
    bookfile = open("books.txt", "r")
    for book in range(num_books):
        name = bookfile.readline().strip()
        titles.append(name)
    
    return titles

def similar_books(num_books, matrix, titles):
    scores = []
    for book in range(num_books):
        scores.append([0]*num_books)
    
    outfile = open("most-similar-books.txt", "w")
    for book1 in range(num_books):
        max_score = 0
        for book2 in range(num_books):
            vector1 = matrix[book1]
            vector2 = matrix[book2]
            scores[book1][book2] = similarity(vector1, vector2)
            if scores[book1][book2] > max_score and book1 != book2:
                max_score = scores[book1][book2]
                max_index = book2
        similar_title = titles[max_index]
        book_title = titles[book1]
        outfile.write(format_similar_message(book_title, similar_title, max_score))
        outfile.write("\n")
    #outfile.close()

def main():
    """
    For each book in books.txt, this program outputs to the file 
    most-similar-books.txt the book and the book that is most similar 
    to it given the cosine similarity between it and all other books
    using the ratings in ratings.txt. This program does not prompt
    the user for any input. For more details, see the homework assignment.
    """
    num_books = 53
    num_users = 32

    matrix = get_ratings(num_books, num_users)
    print(matrix)
    titles = get_titles(num_books)
    print(titles)
    similar_books(num_books, matrix, titles)

if __name__ == "__main__":
    main()