

def wrap(string, max_width):
    start = 0
    s = []
    final = len(string)
    while start < final:
        s.append(string[start:start+max_width])
        start += max_width
        
    return "\n".join(s)

