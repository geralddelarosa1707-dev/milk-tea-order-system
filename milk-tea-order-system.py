print("Welcome to Milk Tea Order System!")

total_bill = 0

receipt = []

size = {
  "small": 25,
  "medium": 30,
  "large": 40
}

type1 = {
  1: "Black",
  2: "Green",
  3: "Oolong",
  4: "Jasmine",
  5: "Wintermelon"
}

type2 = {
  1: "Taro",
  2: "Matcha",
  3: "Chocolate",
  4: "Strawberry",
  5: "Honeydew"
}

def display_types():
  print("\nMilk Tea Types:")
  print("1. Classic Milk Tea")
  print("2. Flavored Milk Tea")

def display_menu(menu):
  for i, flavor in menu.items():
    print(f"{i}. {flavor}")

def display_sizes():
  print("\n------Milk Tea Sizes------")
  for s, price in size.items():
    print(f"{s}: ₱{price}")
  print("--------------------------")

def get_valid_choice(menu):
  choice = input("\nPlease select your choice (Enter a number. You can order as many, separated by comma.): ")
  
  try:
    choices = [int(i.strip()) for i in choice.split(",")]
  except ValueError:
    print("\nPlease enter a valid number.")
    return None

  for i in choices:
    if i not in menu:
      print("\nPlease select a valid option.")
      return None
      
  return choices

def get_valid_size(size):
  choose_size = input("\nPlease select the size you like (small/medium/large): ").lower()
  
  if choose_size in size:
    return choose_size
  return None

def confirm_order():
  return input("\nConfirm order? (y/n): ").lower() == "y"
  
def display_receipt(total_bill, receipt):
  print("\n----------Receipt----------")
  for item in receipt:
    print(f"{item['Drink']} {item['Size']} x{item['Qty']} - ₱{item['Price']}")
  print("---------------------------")
  print(f"Total Bill: ₱{total_bill}")

def repurchase(order_again):
  return order_again.lower() == "y"
  
while True:
  print("\n" + "=" * 50)
  display_types()
  
  try:
    tea_type = int(input("\nPlease select your milk tea type (1-2): "))
      
  except ValueError:
    print("\nPlease enter a valid number.")
    continue

  if tea_type == 1:
    menu = type1
    print("\nClassic Milk Tea Menu:")
  elif tea_type == 2:
    menu = type2
    print("\nFlavored Milk Tea Menu:")
  else:
    print("\nPlease select a valid option.")
    continue

  display_menu(menu)

  choices = get_valid_choice(menu)
  if choices is None:
    continue

  for num in choices:
    drink = menu[num]
    print(f"\nYou have selected '{drink}' Milk Tea.")

    display_sizes()
  
    choose_size = get_valid_size(size)
    if choose_size is None:
      print("\nPlease select a valid size.")
      continue
  
    price = size[choose_size]
  
    try:
      ask_qty = int(input("\nHow many would you like to order? "))
  
      if ask_qty <= 0:
        print("\nPlease enter a valid quantity.")
        continue
  
    except ValueError:
      print("\nPlease enter a valid number.")
      continue
      
    total_price = price * ask_qty
    print(f"\nYour total price is ₱{total_price}")
  
    if not confirm_order():
      print("\nOrder cancelled.")
      continue
      
    total_bill += total_price
  
    receipt.append({
      "Drink": drink,
      "Size": choose_size,
      "Qty": ask_qty,
      "Price": total_price
    })
  
  order_again = input("\nWould you like to order again? (y/n): ")

  if not order_again:
    print("\nPlease select a valid option.")
    continue

  if not repurchase(order_again):
    display_receipt(total_bill, receipt)
    print("\nThank you for ordering!")
    break