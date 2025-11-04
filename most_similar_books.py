from recsys import similarity

# Do not change this function.  You must use this function.
def format_similar_message(source_book_title, 
                           most_similar_title, 
                           similarity_score):
    """Function to produce a properly formatted string for output most similar book."""
    result = f'People who liked {source_book_title}, ' + \
             f'also liked {most_similar_title}. (Score = {similarity_score:.3f})'
    return result

# add functions you write below and then delete this comment.





def main():
    """
    For each book in books.txt, this program outputs to the file 
    most-similar-books.txt the book and the book that is most similar 
    to it given the cosine similarity between it and all other books
    using the ratings in ratings.txt. This program does not prompt
    the user for any input. For more details, see the homework assignment.
    """
    num_books = 3
    num_users = 3
    matrix = []

    for book in range(num_books):
        matrix.append([0]*3)

    ratefile = open("small-test-ratings.txt", "r")
    book_rate = ratefile.readline()
    while book_rate != "":
        book_rate = int(ratefile.readline())
        if book_rate 
    ratefile.close()

    print(matrix)



if __name__ == "__main__":
    main()