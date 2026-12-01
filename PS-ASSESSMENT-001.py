i = input("what iteam you want to buy <weapon>: ")
player_gold = int(input("enter your how much gold you want to spante: "))
a = int(input("enter how many iteams u want to buy: "))
tool = "weapon"
stock_quantity = 10
def purchase_item(player_gold, a):
    price = 5
    if a <= stock_quantity:
        cost = a * price
        stock_quantity - a 
        if cost <= player_gold:
            player_gold -= cost
    
        else:
            return("you need more gold to buy tools!! ")
    else:
        return("there is only 10 tools on the inventory!! ")
    
    return player_gold,  stock_quantity
while i == tool:
    player_gold,  stock_quantity = purchase_item(player_gold, a)
    print(player_gold,  stock_quantity)
    i = input("what iteam you want to buy <weapon>: ")
    player_gold = int(input("enter your how much gold you want to spante: "))
    a = int(input("enter how many iteams u want to buy: "))
    player_gold,  stock_quantity = purchase_item(player_gold,  stock_quantity)