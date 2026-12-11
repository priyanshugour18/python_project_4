units = int(input("Enter no of units used: "))

if units <= 100:
   bill = units*5

elif units <= 200:
     bill = units*7

elif units > 200:
     bill = units*10

else:
     print("invalid units")

if bill > 2000:
       discount = bill - (bill*10/100)

       print("Total electricity bill: ", bill)
       print("with 10 % discount: ", discount)