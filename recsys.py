import math

"""
This module contains functions for building 
recommendation systems.
"""

def similarity(vector1, vector2):
    """
    Returns the cosine similarity between two vectors.  The vectors 
    must have the same length.  If either vector is all zeros, then the 
    similarity is defined to be zero.  Vectors are assumed to be lists that
    contain numbers (ints and floats).
    """
    if len(vector1) != len(vector2):
        raise ValueError("vectors must be same length")
    
    similarity = 0
    num_users = 3
    norm_book_1 = 0
    norm_book_2 = 0

    for k in range(num_users):
        similarity += vector1[k] * vector2[k]

    for k in range(num_users):
        norm_book_1 += (vector1[k])**2
    norm_book_1 = math.sqrt(norm_book_1)
    
    for k in range(num_users):
        norm_book_2 += (vector2[k])**2
    norm_book_2 = math.sqrt(norm_book_2)

    similarity = similarity / (norm_book_1 * norm_book_2)

    return similarity