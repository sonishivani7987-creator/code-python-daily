#
# 🧠 1-line logic:
# 👉 Even index → end me add (append), Odd index → start me add (prepend)
# 🔍 Example samajh lo:
# Input: h t o y n p
# i=0 → append → h
# i=1 → prepend → th
# i=2 → append → tho
# i=3 → prepend → ytho
# i=4 → append → ython
# i=5 → prepend → python


n = int(input())
result = ""

for i in range(n):
    s = input().strip()
    
    if i % 2 == 0:
        result = result + s   # append
    result = s + result   # prepend

print(result)