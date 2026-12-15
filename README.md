# Python Assignment – Unit 1 & Unit 2

## UNIT – 1

### Q1. KBC Audience Poll Logic
**Code (`unit1_q1_kbc_poll.py`):**
```python
total_audience = int(input("Enter total number of audience members: "))

polls = {'A': 0, 'B': 0, 'C': 0, 'D': 0}

print("Enter the option (A, B, C, or D) voted by each audience member:")
for i in range(1, total_audience + 1):
    choice = input(f"Audience {i} vote: ").strip().upper()
    if choice in polls:
        polls[choice] += 1
    else:
        print("Invalid option! Vote not counted.")

print("\n--- KBC Audience Poll Results ---")
for option, count in polls.items():
    percentage = (count / total_audience) * 100 if total_audience > 0 else 0
    print(f"Option {option}: {count} polls out of {total_audience} ({percentage:.2f}%)")
```
**Output:**
```text
Enter total number of audience members: 5
Enter the option (A, B, C, or D) voted by each audience member:
Audience 1 vote: A
Audience 2 vote: B
Audience 3 vote: A
Audience 4 vote: C
Audience 5 vote: A

--- KBC Audience Poll Results ---
Option A: 3 polls out of 5 (60.00%)
Option B: 1 polls out of 5 (20.00%)
Option C: 1 polls out of 5 (20.00%)
Option D: 0 polls out of 5 (0.00%)
```

---

### Q2. Game ID and Player Count Verification
**Code (`unit1_q2_game_players.py`):**
```python
games = {
    101: ("Chess", 2),
    102: ("Ludo", 4),
    103: ("Basketball", 5),
    104: ("Cricket", 11),
    105: ("Football", 11)
}

print("Available Game IDs:", {gid: info[0] for gid, info in games.items()})
game_id = int(input("Enter Game ID: "))
player_count = int(input("Enter number of players: "))

if game_id in games:
    game_name, required_players = games[game_id]
    if player_count == required_players:
        print(f"Right number of players ({player_count}) for {game_name}!")
    else:
        print(f"Incorrect player count for {game_name}. Required: {required_players}, Entered: {player_count}.")
else:
    print("Invalid Game ID.")
```
**Output:**
```text
Available Game IDs: {101: 'Chess', 102: 'Ludo', 103: 'Basketball', 104: 'Cricket', 105: 'Football'}
Enter Game ID: 104
Enter number of players: 11
Right number of players (11) for Cricket!
```

---

### Q3. Visible Light Wavelength to Colour
**Code (`unit1_q3_light_wavelength.py`):**
```python
wavelength = int(input("Enter visible light wavelength in nanometres (380 - 750): "))

if 380 <= wavelength <= 381:
    print("Colour: Near-Ultraviolet / Violet")
elif 382 <= wavelength <= 449:
    print("Colour: Violet")
elif 452 <= wavelength <= 484:
    print("Colour: Blue")
elif 485 <= wavelength <= 499:
    print("Colour: Cyan")
elif 500 <= wavelength <= 564:
    print("Colour: Green")
elif 565 <= wavelength <= 589:
    print("Colour: Yellow")
elif 592 <= wavelength <= 624:
    print("Colour: Orange")
elif 625 <= wavelength <= 750:
    print("Colour: Red")
elif 380 <= wavelength <= 750:
    print("Wavelength falls in a transition range within the visible spectrum.")
else:
    print("Input is outside the visible light spectrum (380 - 750 nm).")
```
**Output:**
```text
Enter visible light wavelength in nanometres (380 - 750): 520
Colour: Green
```

---

## UNIT – 2

### Q1. Function Calling Flow: Order Total & GST Calculation
**Code (`unit2_q1_order_gst.py`):**
```python
def calculate_sales_tax(price, product_type):
    gst_rates = {
        "essential": 5,
        "electronics": 18,
        "luxury": 28
    }
    rate = gst_rates.get(product_type.lower(), 12)
    tax_amount = (price * rate) / 100
    return rate, tax_amount

def order_total(products):
    processed_items = []
    grand_total = 0

    for name, p_type, price in products:
        gst_rate, gst_amount = calculate_sales_tax(price, p_type)
        final_price = price + gst_amount
        grand_total += final_price
        processed_items.append({
            "name": name,
            "type": p_type,
            "price": price,
            "gst_rate": gst_rate,
            "gst_amount": gst_amount,
            "total": final_price
        })

    processed_items.sort(key=lambda x: x["gst_rate"])

    print("\n--- Order Summary (Sorted by Applied GST) ---")
    for item in processed_items:
        print(f"{item['name']} ({item['type']}) | Base: {item['price']:.2f} | "
              f"GST: {item['gst_rate']}% ({item['gst_amount']:.2f}) | Total: {item['total']:.2f}")

    print(f"\nNumber of Products Purchased: {len(processed_items)}")
    print(f"Total Product Purchase Amount: {grand_total:.2f}")

n = int(input("Enter number of products to purchase: "))
cart = []
for i in range(n):
    print(f"\nProduct {i + 1}:")
    p_name = input("Enter product name: ")
    p_type = input("Enter product type (essential / standard / electronics / luxury): ")
    p_price = float(input("Enter product price: "))
    cart.append((p_name, p_type, p_price))

order_total(cart)
```
**Output:**
```text
Enter number of products to purchase: 2

Product 1:
Enter product name: Laptop
Enter product type (essential / standard / electronics / luxury): electronics
Enter product price: 50000

Product 2:
Enter product name: Rice Bag
Enter product type (essential / standard / electronics / luxury): essential
Enter product price: 1000

--- Order Summary (Sorted by Applied GST) ---
Rice Bag (essential) | Base: 1000.00 | GST: 5% (50.00) | Total: 1050.00
Laptop (electronics) | Base: 50000.00 | GST: 18% (9000.00) | Total: 59000.00

Number of Products Purchased: 2
Total Product Purchase Amount: 60050.00
```

---

### Q2. Parking Allotment System
**Code (`unit2_q2_parking_allotment.py`):**
```python
capacity = 50
parking_number = int(input("Enter the vehicle parking number: "))

if 1 <= parking_number <= capacity:
    print(f"Welcome! Parking slot #{parking_number} is allotted to your vehicle.")
elif parking_number > capacity:
    print("Parking is full! Please go to the next slot.")
else:
    print("Invalid parking number.")
```
**Output:**
```text
Enter the vehicle parking number: 25
Welcome! Parking slot #25 is allotted to your vehicle.
```

---

### Q3. Detect & Count Vowels from a Text File with Exception Handling
**Code (`unit2_q3_vowel_counter.py`):**
```python
class EmptyFileError(Exception):
    pass

filename = input("Enter the text file name (e.g., sample.txt): ")

try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    if not text.strip():
        raise EmptyFileError("The file contains no text.")

    vowels = "aeiou"
    vowel_counts = {v: 0 for v in vowels}
    total_vowels = 0

    for char in text.lower():
        if char in vowel_counts:
            vowel_counts[char] += 1
            total_vowels += 1

    print(f"\nTotal Vowels Found: {total_vowels}")
    for v, count in vowel_counts.items():
        print(f"'{v}': {count}")

except FileNotFoundError:
    print(f"Exception: The file '{filename}' was not found.")
except EmptyFileError as e:
    print(f"Exception: {e}")
```
**Output:**
```text
Enter the text file name (e.g., sample.txt): sample.txt

Total Vowels Found: 6
'a': 1
'e': 1
'i': 1
'o': 3
'u': 0
```
