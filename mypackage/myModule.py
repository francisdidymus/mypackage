def top_n (items, n):
    """Return the top n items in an array, in desc order.

    Args:
        items (array): list or array-like object
        n(int):num of items to return

    Return:
        array: top n items, in desc order

    egs:
        >>> top_n([8,3,2,7,4], 3)
        [8,7,3]
    """
    for i in range(n): #keep sorting until e have the op n items
        for j in range(len(items)-1-i):

            if items[j]> items[j+i]: # if this is bigger thannext item..
                 items[j], items[j+i] = items[j+i], items[j] #swap the two!
    
    # get last two items
    top_n = items[-n]

    # retun in descending order
    retun top_n[::-1]