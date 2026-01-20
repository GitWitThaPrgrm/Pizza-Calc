# Calculate total including base price delivery fee and toppings

# User input
size = input("What size pizza would you like? (small or large): ")
toppings = int(input("How many toppings would you like?: "))
distance = int(input("Enter distance: "))
topping_cost = toppings * 1

# Base cost
if size == "small":
    base_cost = 8
elif size == "large":
    base_cost = 12
else:
    print("Please enter a valid option. (small or large)")
    exit()

# Delivery fee
if distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (1 * (distance - 5))

#calculate total
total_cost = base_cost + topping_cost + delivery_fee

# Print results
print(f"Your total cost is: ${total_cost}")