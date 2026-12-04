with open("input03") as f:
    l = [r.strip() for r in f]

    v = len(l)
    s = len(l[0])

    p = 0

    for i in range(v):
        for j in range(s):
            if(l[i][j] != "#"):
                continue
            for k in range(1, v-i):
                for z in range(max(0,k-(s-j-1)), min(k, j+1)):
                    if(l[i+z][j+k-z] == "#" and l[i+k][j+k-(2*z)] == "#" and l[i+k-z][j-z] == "#"):
                        p += 1

    print(p)
