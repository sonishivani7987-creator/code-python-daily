# Given two columns of numbers from 0 to 6, separated by space, played by batsman and bowler in a hand cricket match, find the total number of balls played and the total runs scored by the batsman at the end of the innings.
# The match ends when the batsman plays the same number as the bowler or plays the same number twice continously.
# The number batsman plays will be added to the runs, except when batsman plays 0, the number bowler plays will be added to the runs.
# The number played when the game ends is not counted towards the runs.
# Input Format
# Each line with numbers played by batsman and bowler separated by space.
# Output Format
# Number of balls played and the total runs separated by space.
# Example
# Input:
# 1 4
# 2 3
# 6 2
# 5 1
# 0 2
# 3 3
# Output:
# 6 16
# Explanation
# 1 4 - 1
# 2 3 - 2
# 6 2 - 6
# 5 1 - 5
# 0 2 - 2 (0 played by batsman so 2 is counted as runs)
# 3 3 - out
# Total: 1+2+2+5+2 = 16


# Har line = 1 ball (2 numbers: batsman aur bowler)

# 🔹 Kya karna hai?
# runs add karte jao
# balls count karte jao
# 🔹 Runs ka rule:
# normal → batsman ka number add
# agar batsman = 0 → bowler ka number add
# 🔹 Game kab rukta hai?
# batsman == bowler ❌
# batsman same number repeat kare ❌
# 🔹 Important:
# 👉 jis line pe game khatam → uska run count nahi hota
# 🔹 Output:
# 👉 total balls + total runs
# 🧠 Ek line me:
# “Line-by-line number add karo, rule break hote hi stop karo”



# Start
#   ↓
# Input lo
#   ↓
# Balls count
#   ↓
# Condition check
#   ↓
# YES → Stop
#   ↓
# NO → Run add
#   ↓
# prev update
#   ↓
# repeat

:

# 👉 Har line = 1 ball
# 👉 run = batsman (except 0 → bowler)
# 👉 OUT:

# batsman == bowler
# same number repeat

# 👉 Last ball ka run add nahi hota



balls = 0
runs = 0
prev = None

while True:
    try:
        b, bow = map(int, input().split())
    except:
        break
    
    balls += 1
    
    if b == bow or b == prev:
        break
    
    if b == 0:
        runs += bow
    else:
        runs += b
    
    prev = b

print(balls, runs)




