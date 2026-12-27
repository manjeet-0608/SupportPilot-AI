import sqlite3

# Step 1: Database connect
connection = sqlite3.connect("supportpilot.db")
cursor = connection.cursor()

# Step 2: Table create
cursor.execute("""
CREATE TABLE IF NOT EXISTS complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    complaint TEXT,
    category TEXT,
    priority TEXT,
    status TEXT
)
""")

# Step 3: Customer details
name = input("Enter customer name: ")
complaint = input("Enter complaint: ")
# Automatic category detection
if "payment" in complaint.lower():
    category = "Payment Issue"

elif "order" in complaint.lower():
    category = "Order Issue"

else:
    category = "General Issue"


# Automatic priority detection
if "urgent" in complaint.lower() or "immediately" in complaint.lower():
    priority = "High"

elif "late" in complaint.lower() or "delay" in complaint.lower():
    priority = "Medium"

else:
    priority = "Low"

status = "Pending"

# Step 4: Data insert
cursor.execute("""
INSERT INTO complaints (name, complaint, category, priority, status)
VALUES (?, ?, ?, ?, ?)
""", (name, complaint, category, priority, status))

# Step 5: Save data
connection.commit()

print("Complaint saved successfully!")
# Step 6: Database se complaints fetch karna
cursor.execute("SELECT * FROM complaints")

records = cursor.fetchall()

# Step 7: Complaints display karna
print("\n========== SUPPORTPILOT AI ==========")
print("ID | NAME | COMPLAINT | CATEGORY | PRIORITY | STATUS")
print("------------------------------------")

for record in records:
    print("ID:", record[0])
    print("Name:", record[1])
    print("Complaint:", record[2])
    print("Category:", record[3])
    print("Priority:", record[4])
    print("Status:", record[5])
    print("------------------------------------")
print("\n--- All Complaints ---")

for record in records:
    print(record)

# Step 8: Close database (always last)
connection.close()