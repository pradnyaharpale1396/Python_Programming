def ChkPrime(No):
    i = 1
    Count = 0
    while( No >= i):
        if((No % i) == 0):
            Count = Count + 1
        i = i + 1

    if(Count == 2):
        return True
    else:
        return False