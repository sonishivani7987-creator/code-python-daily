
# 1-line logic:
#  Number sirf ek se divisible hona chahiye (a ya b), dono se nahi


def div_by_exactly_one(num, a, b):
    return (num % a == 0) ^ (num % b == 0)