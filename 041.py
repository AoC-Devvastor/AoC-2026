with open("input04") as f:
    v = 0
    for l in f:
        l = l.strip()
        p = []
        i = 0
        q = []
        while i < len(l):
            if(len(p) > 0 and (l[i] == p[i%len(p)] or l[i] == "?")):
                i += 1
                continue
            
            p.append(l[len(p)])
            if(p[-1] == "?"):
                q.append(len(p)-1)
            
            for g in q:
                j = g + len(p)
                z = "?"
                while(j < len(l)):
                    if(l[j] == "?" or l[j] == z):
                        j += len(p)
                        continue
                    
                    if(z == "?"):
                        z = l[j]
                        j += len(p)
                        continue
                    
                    break
                
                if(z == "?"):
                    z = "r"
                
                p[g] = z
            
            i = 0
            
        v += len(p)
    
    print(v)
