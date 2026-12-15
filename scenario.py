total_cp = 0
total_sp = 0

for day in range(1, 8):
    cost = int(input(f"Enter the cost price of day {day}: "))
    total_cp = total_cp + cost

    selling = int(input(f"Enter the selling price of day {day}: "))
    total_sp = total_sp + selling

print("Total cost price of the whole week =", total_cp)
print("Total selling price of the whole week =", total_sp)

if total_sp > total_cp:
    profit_amt = total_sp - total_cp
    print("Profit amount is:", profit_amt)

    profit_percentage = (profit_amt / total_cp) * 100
    print("Profit percentage is:", profit_percentage)

elif total_sp < total_cp:
    loss_amt = total_cp - total_sp
    print("Loss amount is:", loss_amt)

    loss_percentage = (loss_amt / total_cp) * 100
    print("Loss percentage is:", loss_percentage)

else:
    print("No Profit No Loss")