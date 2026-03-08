def cal_bill(bill_amount, tip_percentage=5):
    tip = bill_amount * tip_percentage/100
    total_bill = bill_amount + tip
    return total_bill
bill_amount = float(input("plz enter a bill: "))
print("your total bill is: ", cal_bill(bill_amount))