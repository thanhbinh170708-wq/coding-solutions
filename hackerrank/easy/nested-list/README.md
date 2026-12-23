# Nested Lists

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given the names and grades for each student in a class of $N$ students, store them in a nested list and print the name(s) of any student(s) having the second lowest grade.

**Note:** If there are multiple students with the second lowest grade, order their names alphabetically and print each name on a new line.

**Example**  
$records = [[\text{"chi"}, 20.0], [\text{"beta"}, 50.0], [\text{"alpha"}, 50.0]]$

The ordered list of scores is $[20.0, 50.0]$, so the second lowest score is $50.0$.  There are two students with that score: $[\text{"beta", "alpha"}]$.  Ordered alphabetically, the names are printed as:
<pre>
alpha
beta
</pre>

**Input Format**

The first line contains an integer, $N$, the number of students. 	
The $2N$ subsequent lines describe each student over $2$ lines.  
- The first line contains a student's name.  
- The second line contains their grade. 


**Constraints**

- $2 \le N \le 5$  
- There will always be one or more students having the second lowest grade. 

**Output Format**

Print the name(s) of any student(s) having the second lowest grade in. If there are multiple students, order their names alphabetically and print each one on a new line.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-23T06:59:59.513Z  

```py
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
        

```

---

[View on HackerRank](https://www.hackerrank.com/challenges/nested-list/problem)