k = input().split()
m = int(k[1])
end = m-6
s =".|."
while len(s) <= end:
    print(f"{s:-^21}")
    s = s + ".|..|."
print(f"{'WELCOME':-^21}")
s = s[6:]
while len(s) >= 3:
    print(f"{s:-^21}")
    s = s[6:]
