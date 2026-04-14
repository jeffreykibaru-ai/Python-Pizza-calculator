 #  STATIC INPUTS
pizza_price_map = {"small": 8, "large": 12}
toppings_unit_price = 1
deliver_fee = 2
extra_mile_rate = 1
free_distance_limit = 42
base_distance_limit = 5
total_cost = 0

#  DYNAMIC INPUTS
# ask for size and make it lower case
size = input("Enter pizza size (small/large):  ").lower()
# ask for toppings
num_toppings = int(input("How many toppings would you like? "))
#ask for distance
distance = float(input("How many miles away are you? "))

# EXTRA FORMULAS
# We calculate these only if distance is over the limit to avoid negative numbers
if distance > base_distance_limit:
    extra_miles = distance - base_distance_limit
    extra_delivery_fee = extra_mile_rate * extra_miles
else:
    extra_miles = 0
    extra_delivery_fee = 0

#  PROCESSES
subtotal = pizza_price_map.get(size, 8.0)
#add topings to the subtotal
topping_total = num_toppings * toppings_unit_price
subtotal += topping_total

#addto total cost
total_cost = subtotal

#  DELIVERY FEE LOGIC
# Tier 3: Over 5 miles
if distance > base_distance_limit:
    total_extra = 1 * extra_miles
    delivery_total = deliver_fee + total_extra
    total_cost = total_cost + delivery_total

# Tier 2: Between 4 and 5 miles
elif distance > free_distance_limit:
    delivery_total = deliver_fee
    total_cost = total_cost + delivery_total

# Tier 1: 4 miles or less
else:
    delivery_total = 0
    total_cost = total_cost + 0

# --- 4. OUTPUTS (The Order Details) ---
print("\n--- YOUR ORDER DETAILS ---")
print(f"Pizza Size: {size}")
print(f"Toppings: {num_toppings} x ${toppings_unit_price} = ${topping_total}")
print(f"Delivery Distance: {distance} miles")
print(f"Delivery Fee: ${delivery_total}")
print(f"TOTAL COST: ${total_cost}")
