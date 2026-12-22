import delivery_module

print("===== SMART DELIVERY TRACKER =====")
name = input("\nCustomer name: ")
price = float(input("Product price: "))
quantity = int(input("Quantity: "))
delivery_type = input("Delivery type (standard/express): ").lower()

order_id = delivery_module.generate_order_id()
subtotal = delivery_module.calculate_subtotal(price, quantity)
discount = delivery_module.calculate_discount(subtotal)
delivery_fee = delivery_module.calculate_delivery_fee(delivery_type)
total = delivery_module.calculate_final_total(subtotal, discount, delivery_fee)
delivery_date = delivery_module.get_delivery_date(delivery_type)

delivery_module.display_order(
    name,
    order_id,
    subtotal,
    discount,
    delivery_fee,
    total,
    delivery_date
)