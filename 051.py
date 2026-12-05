with open("input05") as f:
    o = {
        "C": set(),
        "M": set(),
        "D": set(),
        "R": set(),
        "O": set(),
        "B": set()
    }
    
    for b in f.read().split(" "):
        b = b.strip()
        match(b[1]):
            case "*":
                o["M"].add(int(b[2:-1]))
            case "/":
                o["D"].add(int(b[2:-1]))
            case "o":
                o["O"].add(0)
            case "b":
                o["B"].add(0)
            case _:
                if("-" in b):
                    o["R"].add((b[1:b.index("-")], b[b.index(">")+1:-1]))
                else:
                    o["C"].add(int(b[1:-1]))
    
    t: list[set] = [set([0]), set(), set()]
    u = 0
    
    for c in o["C"]:
        t[u].add(c)
    
    for r in o["R"]:
        if(r[0] == "0"):
            t[u].add(int(r[1]))
    
    for _ in range(2):
        u += 1
        for s,p in o.items():
            for d in p:
                for k in t[u-1]:
                    match(s):
                        case "C":
                            k = k * 10 + d
                        case "M":
                            k *= d
                        case "D":
                            k //= d
                        case "B":
                            if(len(str(k)) <= 1):
                                k = 0
                            else:
                                k = int(str(k)[:-1])
                        case "R":
                            k = int(str(k).replace(d[0], d[1]))
                        case "O":
                            r = ""
                            while k > 0:
                                r = str(k%8) + r
                                k //= 8
                            k = int(r) if r != "" else 0
                    if(k not in set().union(*[z for z in t[0:u]])):
                        t[u].add(k)
        
    print(o)
    print(t)
    print(sum([sum(q) for q in t]))
