
# Collect interactive user inputs
name = input("Enter Name: ")
student_id = input("Enter Student ID: ")
acceptance_fee = float(input("Enter Acceptance Fee (NGN): "))
school_fees = float(input("Enter School Fees (NGN): "))

# Calculate total money paid
total_paid = acceptance_fee + school_fees

# Output student summary
print("--- Student Payment Receipt ---")
print("Name:", name)
print("Student ID:", student_id)
print("Acceptance Fee (NGN):", acceptance_fee)
print("School Fees (NGN):", school_fees)
print("Total Paid (NGN):", total_paid)
