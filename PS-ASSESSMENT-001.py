i = input("what iteam you want to buy <weapon>: ")
player_gold = int(input("enter your how much gold you want to spante: "))
a = int(input("enter how many iteams u want to buy: "))
tool = "weapon"
def purchase_item(player_gold, a):
    amount = 10
    price = 5
    if a <= amount:
        x = a * price
        amount -= a 
        if x <= player_gold:
            g = player_gold - x
    
        else:
            return("you need more gold to buy tools!! ")
    else:
        return("there is only 10 tools on the inventory!! ")
    return g,  amount
while i == tool:
    result = purchase_item(player_gold, a)
    print(result)
    i = input("what iteam you want to buy <weapon>: ")
    player_gold = int(input("enter your how much gold you want to spante: "))
    a = int(input("enter how many iteams u want to buy: "))
    result = purchase_item(player_gold, a)