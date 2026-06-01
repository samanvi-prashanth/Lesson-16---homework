total = int(input("Enter your total bill amount : "))
paid = int(input("Enter amount paid : "))
def due(total,paid) :
     return paid - total
if paid - total > 0 : 
    print("Shopkeeper has to pay customer",due(total,paid))
if paid - total == 0 :
    print("The bill is cleared !")
if paid - total < 0 :
    print("Customer has to pay shopkeeper",abs(due(total,paid)))