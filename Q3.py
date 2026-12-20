# Question 3: Online shopping discount eligibility

order_amount = float(input("Enter the order amount (Rs): "))
membership_input = input("Are you a member? (yes/no): ")
is_member = membership_input.strip().lower() == "yes"

if order_amount < 0 or order_amount > 100000:
    print("Invalid order amount! Amount must be between Rs 0 and Rs 1,00,000.")
else:
    if order_amount >= 5000:
        discount_percent = 15
        status = "Eligible for 15% discount"
    elif order_amount >= 2000 and is_member:
        discount_percent = 10
        status = "Eligible for 10% member discount"
    else:
        discount_percent = 0
        status = "Not eligible for a discount"

    discount_amount = order_amount * (discount_percent / 100)
    final_amount = order_amount - discount_amount

    print("\n--- Order Summary ---")
    print("Original Amount: Rs", order_amount)
    print("Discount Amount: Rs", discount_amount)
    print("Final Payable Amount: Rs", final_amount)
    print("Eligibility Status:", status)
