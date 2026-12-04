with open("input03") as f:
    l = [r.strip() for r in f]

    v = len(l)
    s = len(l[0])

    p = 0

    for i in range(v):
        for j in range(s):
            if(l[i][j] != "#"):
                continue

            for k in range(1, min(v-i, s-j)):
                if(l[i+k][j] == "#" and l[i][j+k] == "#" and l[i+k][j+k] == "#"):
                    p += 1

    print(p)
