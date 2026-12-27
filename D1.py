
# Part 1: Customer details

customer = {
    "name": input("Enter your name: "),
    "complaint": input("Enter your complaint: "),
    "status": "Pending"
}

# Part 2: Complaint category

if "payment" in customer["complaint"].lower():
    category = "Payment Issue"

elif "order" in customer["complaint"].lower():
    category = "Order Issue"

else:
    category = "General Issue"


# Part 3: Function

def show_customer():
    print("\n--- Customer Details ---")
    print("Customer name:", customer["name"])
    print("Complaint:", customer["complaint"])
    print("Category:", category)
    print("Status:", customer["status"])


# Part 4: Function call

show_customer()
