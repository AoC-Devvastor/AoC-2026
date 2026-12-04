with open("input02") as f:
    i = ["v", "b", "g", "y", "o"]
    
    n = {
        "r": 0,
        "o": 0,
        "y": 0,
        "g": 0,
        "b": 0,
        "v": 0
    }
    
    p = f.readline().strip()
    #p = "roygbvroygbvroygbv"
    
    for c in p:
        n[c] += 1
    
    a = "r"
    d = n[a] * 6
    s = 5
    for z in i:
        if(n[z] > 0):
            d += (n[z]-1) * 6 + s
            s = 5
        else:
            s -= 1

    print(d)
