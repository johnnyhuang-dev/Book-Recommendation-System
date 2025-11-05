import math
import pytest
from recsys import similarity

def test_similarity_no_ratings():
    """
    This test sends a vector with all zeros into recsys.similarity and
    verifies that the result is 0.0.  The test checks many different 
    lengths of vectors (typical vector lengths of 1 to 3).  The test is 
    careful to check both vectors being all zeros, and one vector 
    being all zeros with the other vector not being all zeros.  
    """
    num_users = 32
    
    vector1 = [0]*num_users
    vector2 = [0]*num_users
    expected = 0

    assert (similarity(vector1, vector2)) == pytest.approx(expected)

    vector1 = [0]*num_users
    vector2 = [1]*num_users
    expected = 0

    assert (similarity(vector1, vector2)) == pytest.approx(expected)

def test_similarity_identical_books():
    """
    This test sends two identical vectors to the recsys.similarity function
    and asserts that the similarity is reported to be 1.0 within a tolerance of
    0.0001.  The test checks many different vectors and lengths of vectors 
    (typical vector lengths of 1 to 3).  Note that an all zero vector has 
    a similarity of zero with itself and not similarity of 1.
    """
    # To test that two numbers, actual and expected, are within 0.0001 of 
    #  each other, do:
    #  assert math.isclose(actual, expected, abs_tol=0.0001)
    #
    # For more info: https://docs.python.org/3/library/math.html#math.isclose
    #
    # Add your code below.  When done, delete this comment.
    num_users = 32

    vector1 = [1]*num_users
    vector2 = [1]*num_users
    expected = 1.0

    assert math.isclose(similarity(vector1, vector2), expected, abs_tol=0.0001)

def test_similarity_diff_books():
    """
    This test sends two different vectors to the recsys.similarity function
    and asserts that the similarity is reported to be within a tolerance of
    0.0001 of the hand computed cosine similarity.  The test checks many 
    different vector pairs and lengths of vectors (typical vector lengths of
    1 to 3). 
    """
    # To be written by student.  When done, delete this comment.
    num_users = 32

    vector1 = [1]*num_users
    vector2 = [2]*num_users
    expected = (2*num_users) / (math.sqrt(1*num_users) * math.sqrt(4*num_users))

    assert math.isclose(similarity(vector1, vector2), expected, abs_tol=0.0001)

    
