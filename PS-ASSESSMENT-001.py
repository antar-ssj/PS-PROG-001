i = input("what iteam you want to buy <weapon>: ")
player_gold = int(input("enter your how much gold you want to spante: "))
a = int(input("enter how many iteams u want to buy: "))
tool = "weapon"
def purchase_item(player_gold, a):
    stock_quantity = 10
    price = 5
    if a <= stock_quantity:
        x = a * price
        stock_quantity - a 
        if x <= player_gold:
            cost = player_gold - x
    
        else:
            return("you need more gold to buy tools!! ")
    else:
        return("there is only 10 tools on the inventory!! ")
    
    return cost,  stock_quantity
while i == tool:
    result = purchase_item(player_gold, a)
    print(result)
    i = input("what iteam you want to buy <weapon>: ")
    player_gold = int(input("enter your how much gold you want to spante: "))
    a = int(input("enter how many iteams u want to buy: "))
    result = purchase_item(result)