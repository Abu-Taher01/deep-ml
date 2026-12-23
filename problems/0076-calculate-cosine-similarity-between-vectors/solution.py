import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """

    sum_magni = np.sqrt(np.sum([x**2 for x in v1])) * np.sqrt(np.sum([x**2 for x in v2]))

    dot = sum(x*y for x,y in zip(v1,v2))

    return dot/sum_magni