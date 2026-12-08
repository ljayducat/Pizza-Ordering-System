import tkinter as tk
from tkinter import ttk, messagebox

pizza_prices = {
    "Cookies and Cream": 150,
    "Boracay": 140,
    "Eden Cheese": 100,
    "Mamahalin Bacon": 250
}

size_prices = {
    "Smallest": 79,
    "Mediumest": 149,
    "Largest": 259
}

topping_prices = {
    "Extra Cheesy": 45,
    "Mushrooms from Can": 50,
    "Bake on": 60
}

window = tk.Tk()
window.title("Pizza Ordering System")
window.geometry("1050x650")
window.resizable(True, True)
window.configure(bg="#12161f")

pizza_var = tk.StringVar(value="Pepperoni")
size_var = tk.StringVar(value="Small")
quantity_var = tk.IntVar(value=1)

topping_vars = {
    topping: tk.BooleanVar(value=False)
    for topping in topping_prices
}

title = tk.Label(
    window,
    text="PIZZA ORDERING SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#12161f",
    fg="#1e3a8a"
)
title.pack(pady=15)

main_container = tk.Frame(
    window,
    bg="#12161f"
)
main_container.pack(fill="both", expand=True, padx=20, pady=(0, 20))

main_container.columnconfigure(0, weight=1)
main_container.columnconfigure(1, weight=1)
main_container.rowconfigure(0, weight=1)

left_panel = tk.Frame(
    main_container,
    bg="#12161f"
)
left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

right_panel = tk.Frame(
    main_container,
    bg="#1b2232",
    padx=20,
    pady=20
)
right_panel.grid(row=0, column=1, sticky="nsew", padx=(12, 0))

order_frame = tk.Frame(
    left_panel,
    bg="#1b2232",
    padx=25,
    pady=20
)
order_frame.pack(fill="x")

tk.Label(
    order_frame,
    text="Select Pizza Flavor:",
    font=("Arial", 12, "bold"),
    bg="#1b2232",
    fg="white"
).pack(anchor="w")

pizza_dropdown = ttk.Combobox(
    order_frame,
    textvariable=pizza_var,
    values=list(pizza_prices.keys()),
    state="readonly",
    font=("Arial", 11)
)
pizza_dropdown.pack(fill="x", pady=8)

tk.Label(
    order_frame,
    text="Select Pizza Size:",
    font=("Arial", 12, "bold"),
    bg="#1b2232",
    fg="white"
).pack(anchor="w", pady=(12, 5))

for size, price in size_prices.items():
    tk.Radiobutton(
        order_frame,
        text=f"{size} (+₱{price})",
        variable=size_var,
        value=size,
        font=("Arial", 11),
        bg="#1b2232",
        fg="white",
        selectcolor="#0f172a",
        activebackground="#1b2232",
        activeforeground="white"
    ).pack(anchor="w")

tk.Label(
    order_frame,
    text="Select Extra Toppings:",
    font=("Arial", 12, "bold"),
    bg="#1b2232",
    fg="white"
).pack(anchor="w", pady=(12, 5))

for topping, price in topping_prices.items():
    tk.Checkbutton(
        order_frame,
        text=f"{topping} (+₱{price})",
        variable=topping_vars[topping],
        font=("Arial", 11),
        bg="#1b2232",
        fg="white",
        selectcolor="#0f172a",
        activebackground="#1b2232",
        activeforeground="white"
    ).pack(anchor="w")

tk.Label(
    order_frame,
    text="Quantity:",
    font=("Arial", 12, "bold"),
    bg="#1b2232",
    fg="white"
).pack(anchor="w", pady=(12, 5))

quantity_spinbox = tk.Spinbox(
    order_frame,
    from_=1,
    to=50,
    textvariable=quantity_var,
    font=("Arial", 12),
    width=10,
    bg="#0f172a",
    fg="white"
)
quantity_spinbox.pack(anchor="w")

def calculate_total():
    pizza = pizza_var.get()
    size = size_var.get()

    try:
        quantity = int(quantity_var.get())
        if quantity < 1 or quantity > 99:
            raise ValueError
    except (ValueError, tk.TclError):
        messagebox.showerror(
            "Invalid Quantity",
            "Please enter a quantity between 1 and 99."
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Order",
        "Are you sure you want to place this order?"
    )
    if not confirm:
        return

    pizza_price = pizza_prices[pizza]
    size_price = size_prices[size]

    selected_toppings = [
        topping
        for topping, variable in topping_vars.items()
        if variable.get()
    ]

    topping_price = sum(
        topping_prices[topping]
        for topping in selected_toppings
    )

    total_per_pizza = pizza_price + size_price + topping_price
    total = total_per_pizza * quantity

    receipt_text.delete("1.0", tk.END)
    receipt_text.insert(
        tk.END,
        "========== ORDER RECEIPT ==========\n\n"
    )
    receipt_text.insert(tk.END, f"Pizza Flavor: {pizza} (₱{pizza_price:,.2f})\n")
    receipt_text.insert(tk.END, f"Pizza Size: {size} (+₱{size_price:,.2f})\n")
    receipt_text.insert(tk.END, "Extra Toppings:\n")

    if selected_toppings:
        for topping in selected_toppings:
            receipt_text.insert(
                tk.END,
                f"  - {topping}: +₱{topping_prices[topping]:,.2f}\n"
            )
    else:
        receipt_text.insert(tk.END, "  - No extra toppings (₱0.00)\n")

    receipt_text.insert(tk.END, f"Toppings Subtotal (per pizza): ₱{topping_price:,.2f}\n")
    receipt_text.insert(tk.END, f"Quantity: {quantity}\n")
    receipt_text.insert(tk.END, f"Price per Pizza: ₱{total_per_pizza:,.2f}\n")
    receipt_text.insert(tk.END, f"Subtotal ({quantity}x): ₱{total:,.2f}\n")
    receipt_text.insert(tk.END, "-----------------------------------\n")
    receipt_text.insert(tk.END, f"TOTAL AMOUNT: ₱{total:,.2f}\n")

def reset_order():
    pizza_var.set("Pepperoni")
    size_var.set("Small")
    quantity_var.set(1)

    for variable in topping_vars.values():
        variable.set(False)

    receipt_text.delete("1.0", tk.END)

button_frame = tk.Frame(
    left_panel,
    bg="#12161f"
)
button_frame.pack(pady=15)

calculate_button = tk.Button(
    button_frame,
    text="PLACE ORDER",
    font=("Arial", 11, "bold"),
    bg="#1e3a8a",
    fg="white",
    width=18,
    command=calculate_total
)
calculate_button.grid(row=0, column=0, padx=8)

reset_button = tk.Button(
    button_frame,
    text="RESET",
    font=("Arial", 11, "bold"),
    bg="#172554",
    fg="white",
    width=12,
    command=reset_order
)
reset_button.grid(row=0, column=1, padx=8)

tk.Label(
    right_panel,
    text="ORDER SUMMARY",
    font=("Arial", 14, "bold"),
    bg="#1b2232",
    fg="#1e3a8a"
).pack(pady=(0, 10))

receipt_text = tk.Text(
    right_panel,
    height=22,
    width=50,
    font=("Consolas", 11),
    bg="#0f172a",
    fg="white",
    insertbackground="white"
)
receipt_text.pack(fill="both", expand=True)

window.mainloop()