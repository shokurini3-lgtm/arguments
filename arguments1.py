def total_calc(bill_amount, tip_perc):
    tip=(tip_perc/100)*bill_amount
    total= bill_amount+tip
    total = round(total,2)
    print("total bill amount is ", total)



total_calc(1000,20)
total_calc(2300,58)
