n = int(input())
dicta = {}
for i in range(n):
    name = input()
    score = float(input())
    dicta[name] = score
dicta = dict(sorted(dicta.items(),key=lambda item : (item[1],item[0])))
first = next(iter(dicta.values()))
true_value = None
dem = 0
for key_name, val in dicta.items():
    if true_value == None and val > first:
        true_value = val 
    if val == true_value:
        print(key_name)
        
