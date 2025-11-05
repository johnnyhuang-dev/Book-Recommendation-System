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
    num_users = 32
    norm1 = 0
    norm2 = 0

    for k in range(num_users):
        similarity += (vector1[k] * vector2[k])
        norm1 += (vector1[k])**2
        norm2 += (vector2[k])**2

    norm1 = math.sqrt(norm1)
    norm2 = math.sqrt(norm2)

    if norm1 == 0 or norm2 == 0:
        return 0

    return similarity / (norm1 * norm2)