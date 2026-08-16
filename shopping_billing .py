print("--------BANK MENU-------")
print("1.Rice")
print("2.Milk")
print("3.Biscuit")
print("4.Exit")
cost=0
Rice=50
Milk=30
Biscuit=20
total=0
items=[]
quantities=[]
while True:
    choice=int(input("enter your choice:"))
    if(choice==1):
        print("you succsefully selected Rice")
        while True:
         quantity=int(input("enter how many you want:"))
         if quantity>0:
            break
         else:
            print("invalid Quantity")
        items.append("Rice")
        quantities.append(quantity) 
        cost=Rice*quantity
        total=total+cost
        print("your order price is: ",cost)
        print("can you want anoth item")
    elif(choice==2):
      print("you successfully selected Milk")
      while True:
         quantity=int(input("enter how many you want:"))
         if quantity>0:
            break
         else:
            print("invalid Quantity")
      items.append("Milk")
      quantities.append(quantity)
      cost=Milk*quantity
      total=total+cost
      print("your price for this order is: ",cost)
      print("Can you want another item")
    elif(choice==3):
        print("you succesfully enter Biscuit")
        while True:
           quantity=int(input("enter how many you want:"))
           if items>0:
              break
           else:
              print("Invalid Quantity")
        items.append("Biscuit")
        quantities.append(quantity) 
        cost=Biscuit*quantity
        total=total+cost
        print("your order price is: ",cost)
        print("can you want anoth item")
    elif(choice==4):
        print("Thnks for visiting our store")
        break
    else:
        print("invalid choice")
print("your total amount is: ",total)
for i in range(len(items)):
    if items[i]=="Rice":
        price=50
    elif items[i]=="milk":
        price=30
    elif items[i]=="Biscuit":
        price=20
    cost= quantities[i]*price
    print(items[i],"x",quantities[i], "=",cost)

