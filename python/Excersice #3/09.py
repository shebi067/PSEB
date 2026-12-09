
#Q9: Shopping cart with discount
cart = {}

while True:
    print("\n--- Shopping Cart Menu ---")
    print("1. Add item")
    print("2. View cart")
    print("3. Checkout")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        name = input("Enter item name: ").strip()
        price = float(input("Enter item price: "))
        if name in cart:
            cart[name] += price
        else:
            cart[name] = price
        print(f"Added '{name}' (Rs {price}) to cart.")

    elif choice == "2":
        if not cart:
            print("Your cart is empty.")
        else:
            print("\nItems in your cart:")
            total = 0
            for item, price in cart.items():
                print(f"- {item}: Rs {price}")
                total += price
            print(f"Total: Rs {total}")

    elif choice == "3":
        total = 0
        for price in cart.values():
            total += price

        print(f"\nSubtotal: Rs {total}")
        if total > 5000:
            discount = total * 0.10
            final_total = total - discount
            print(f"10% discount applied (-Rs {discount:.2f})")
            print(f"Final Total: Rs {final_total:.2f}")
        else:
            print(f"Final Total: Rs {total}")

        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")