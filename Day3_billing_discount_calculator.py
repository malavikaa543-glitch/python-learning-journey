def calculate_bill(price: float, quantity: int) -> float:
    total = price * quantity
    return total

def calculate_discount(total: float) -> float:

    if total > 5000:
        discount = total * 0.10

    elif total > 2000:
        discount = total * 0.05

    else:
        discount = 0

    return discount

def calculate_final_amount(total: float, discount: float) -> float:
    final_amount = total - discount
    return final_amount

print("BILLING AND DISCOUNT CALCULATOR")

customer_name = input("Enter customer name: ")

price = float(input("Enter product price: "))

quantity = int(input("Enter quantity: "))

total_bill = calculate_bill(price, quantity)

discount = calculate_discount(total_bill)

final_amount = calculate_final_amount(total_bill, discount)

print("\nCUSTOMER BILL")

print("Customer Name:", customer_name)

print("Product Price:", price)

print("Quantity:", quantity)

print("Total Bill:", total_bill)

print("Discount:", discount)

print("Final Amount:", final_amount)
