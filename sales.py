# Sales and Revenue Analysis Program

# Product Details
product_name = input("Enter Product Name: ")

price = float(input("Enter Price per Unit: "))
quantity_sold = int(input("Enter Quantity Sold: "))
available_stock = int(input("Enter Available Stock: "))

# Revenue Calculation
revenue = price * quantity_sold

# Stock Analysis
remaining_stock = available_stock - quantity_sold

# Sales Performance
if quantity_sold >= 100:
    performance = "Excellent Sales"
elif quantity_sold >= 50:
    performance = "Good Sales"
elif quantity_sold >= 20:
    performance = "Average Sales"
else:
    performance = "Low Sales"

# Display Report
print("\n========== SALES & REVENUE REPORT ==========")
print("Product Name      :", product_name)
print("Price per Unit    : ₹", price)
print("Quantity Sold     :", quantity_sold)
print("Available Stock   :", available_stock)
print("Remaining Stock   :", remaining_stock)
print("Total Revenue     : ₹", revenue)
print("Sales Performance :", performance)
print("============================================")