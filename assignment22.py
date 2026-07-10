# Write a function compute_electricity_bill that returns the electricity bill amount based on the number of units consumed.
# If the units consumed are less than or equal to 200, the cost per unit is 0.5.
# If the units consumed are less than or equal to 400, the cost per unit is 0.75 plus a fixed extra charge of Rs150.
# If the units consumed are more than 400, the cost per unit is 0.90 plus a fixed extra charge of Rs300.
# The function should return the total amount as a float.
# NOTE: This is a function-type question; you only need to complete the function definitionno input reading or printing is required.
# Example
# compute_electricity_bill(200) -> 100.00
# compute_electricity_bill(210) -> 236.50
# compute_electricity_bill(412) -> 670.80


def compute_electricity_bill(units):
    if units <= 200:
        bill = units * 0.5
    elif units <= 400:
        bill = units * 0.75 + 150
    else:
        bill = units * 0.90 + 300
    
    return float(bill)