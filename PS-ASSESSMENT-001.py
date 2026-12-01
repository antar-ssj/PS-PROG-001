
tool = "weapon"
player_gold = 100
stock_quantity = 10


def purchase_item(player_gold, quantity, stock_quantity):
    price = 5
    cost = quantity * price

    if quantity <= 0:
        return player_gold, stock_quantity, "Invalid quantity"

    if quantity > stock_quantity:
        return player_gold, stock_quantity, "Not enough stock"

    if cost > player_gold:
        return player_gold, stock_quantity, "Not enough gold"

    player_gold -= cost
    stock_quantity -= quantity

    return player_gold, stock_quantity, "Purchase successful"


item = input("What item do you want to buy? ")

while item == tool:
    quantity = int(input("How many tools do you want? "))

    player_gold, stock_quantity, message = purchase_item(
        player_gold,
        quantity,
        stock_quantity
    )

    print(message)
    print("Gold:", player_gold)
    print("Stock:", stock_quantity)

    item = input("What item do you want to buy? ")
