# KBC Audience Poll Logic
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
