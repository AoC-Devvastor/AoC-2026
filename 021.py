with open("input02") as f:
    i = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }
    d = 0
    a = 0
    p = f.readline().strip()
    #p = "obbvb"
    for c in p:
        k = i[c] - a
        if(0 < k < len(i)):
            d += k
        else:
            d += k + len(i)
        a = i[c]
    
    print(d)
