# BUSINESS INVENTORY MANAGEMENT SYSTEM 

import tkinter as tk
from tkinter import messagebox
import pandas as pd
import matplotlib.pyplot as plt

#INVENTORY LOGIC#

def add_item(inventory, rolling_id, name, qty):
    if not name.strip() or qty < 0:
        return False
    inventory[rolling_id] = (name.strip(), qty)
    return True

def update_quantity(inventory, item_id, new_qty):
    if item_id not in inventory or new_qty < 0:
        return False
    name, _ = inventory[item_id]
    inventory[item_id] = (name, new_qty)
    return True

def update_name(inventory, item_id, new_name):
    if item_id not in inventory or not new_name.strip():
        return False
    _, qty = inventory[item_id]
    inventory[item_id] = (new_name.strip(), qty)
    return True

def search_by_id(inventory, item_id):
    return inventory.get(item_id)

def search_by_name(inventory, name):
    name = name.strip().lower()
    return [(i, n, q) for i, (n, q) in inventory.items() if n.lower() == name]


#TKINTER GUI#
root = tk.Tk()
root.title("Business Inventory Management")
root.geometry("500x700")

inventory = {}
rolling_id = 1

#Display area#
display = tk.Text(root, width=50, height=10)
display.grid(row=0, column=0, columnspan=3, padx=10, pady=10)

def refresh_display():
    display.delete("1.0", tk.END)
    if not inventory:
        display.insert(tk.END, "Inventory is empty.\n")
    else:
        display.insert(tk.END, "ID   Name                     Qty\n")
        display.insert(tk.END, "-"*40 + "\n")
        for i, (n, q) in sorted(inventory.items()):
            display.insert(tk.END, f"{i:<4} {n:<25} {q:>4}\n")


#ADD ITEM#
tk.Label(root, text="Item Name:").grid(row=1, column=0)
entry_name = tk.Entry(root)
entry_name.grid(row=1, column=1)
tk.Label(root, text="Quantity:").grid(row=2, column=0)
entry_qty = tk.Entry(root)
entry_qty.grid(row=2, column=1)

def add_item_gui():
    global rolling_id
    name = entry_name.get()
    try:
        qty = int(entry_qty.get())
    except ValueError:
        messagebox.showerror("Error", "Quantity must be a number.")
        return

    if add_item(inventory, rolling_id, name, qty):
        messagebox.showinfo("Success", f"Item '{name}' added with ID {rolling_id}")
        rolling_id += 1
        entry_name.delete(0, tk.END)
        entry_qty.delete(0, tk.END)
        refresh_display()
    else:
        messagebox.showerror("Error", "Invalid name or quantity.")

tk.Button(root, text="Add Item", command=add_item_gui).grid(row=3, column=0, columnspan=2, pady=5)


#UPDATE QUANTITY#
tk.Label(root, text="Item ID:").grid(row=4, column=0)
entry_id = tk.Entry(root)
entry_id.grid(row=4, column=1)
tk.Label(root, text="New Qty:").grid(row=5, column=0)
entry_newqty = tk.Entry(root)
entry_newqty.grid(row=5, column=1)

def update_qty_gui():
    try:
        i_id = int(entry_id.get())
        n_qty = int(entry_newqty.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")
        return

    if update_quantity(inventory, i_id, n_qty):
        messagebox.showinfo("Success", "Quantity updated successfully.")
        entry_id.delete(0, tk.END)
        entry_newqty.delete(0, tk.END)
        refresh_display()
    else:
        messagebox.showerror("Error", "Invalid ID or quantity.")

tk.Button(root, text="Update Quantity", command=update_qty_gui).grid(row=6, column=0, columnspan=2, pady=5)


#UPDATE ITEM NAME
tk.Label(root, text="Item ID (Rename):").grid(row=7, column=0)
entry_rename_id = tk.Entry(root)
entry_rename_id.grid(row=7, column=1)
tk.Label(root, text="New Name:").grid(row=8, column=0)
entry_new_name = tk.Entry(root)
entry_new_name.grid(row=8, column=1)

def update_name_gui():
    try:
        i_id = int(entry_rename_id.get())
    except ValueError:
        messagebox.showerror("Error", "Item ID must be a number.")
        return

    new_name = entry_new_name.get()
    if update_name(inventory, i_id, new_name):
        messagebox.showinfo("Success", "Item name updated successfully.")
        entry_rename_id.delete(0, tk.END)
        entry_new_name.delete(0, tk.END)
        refresh_display()
    else:
        messagebox.showerror("Error", "Invalid ID or name.")

tk.Button(root, text="Update Name", command=update_name_gui).grid(row=9, column=0, columnspan=2, pady=5)


#SEARCH ITEM
tk.Label(root, text="Search by ID:").grid(row=10, column=0)
entry_search_id = tk.Entry(root)
entry_search_id.grid(row=10, column=1)
tk.Label(root, text="Search by Name:").grid(row=11, column=0)
entry_search_name = tk.Entry(root)
entry_search_name.grid(row=11, column=1)

def search_item_gui():
    if entry_search_id.get():
        try:
            item_id = int(entry_search_id.get())
        except ValueError:
            messagebox.showerror("Error", "Enter a valid ID.")
            return

        result = search_by_id(inventory, item_id)
        if result:
            n, q = result
            messagebox.showinfo("Result", f"ID: {item_id}\nName: {n}\nQty: {q}")
        else:
            messagebox.showinfo("Result", "No item found with that ID.")
    elif entry_search_name.get():
        name = entry_search_name.get()
        results = search_by_name(inventory, name)
        if results:
            msg = "\n".join([f"ID: {i}, Name: {n}, Qty: {q}" for i, n, q in results])
            messagebox.showinfo("Result", msg)
        else:
            messagebox.showinfo("Result", "No item found with that name.")
    else:
        messagebox.showerror("Error", "Enter ID or Name to search.")

tk.Button(root, text="Search Item", command=search_item_gui).grid(row=12, column=0, columnspan=2, pady=5)


#DELETE ITEM#
tk.Label(root, text="Item ID (Delete):").grid(row=13, column=0)
entry_delete_id = tk.Entry(root)
entry_delete_id.grid(row=13, column=1)

def delete_item_gui():
    try:
        item_id = int(entry_delete_id.get())
    except ValueError:
        messagebox.showerror("Error", "Enter a valid Item ID.")
        return
    if item_id in inventory:
        del inventory[item_id]
        messagebox.showinfo("Deleted", f"Item ID {item_id} deleted.")
        refresh_display()
    else:
        messagebox.showerror("Error", "Item not found.")

tk.Button(root, text="Delete Item", command=delete_item_gui).grid(row=14, column=0, columnspan=2, pady=5)


#EXPORT INVENTORY#
def export_inventory():
    if not inventory:
        messagebox.showerror("Error", "Inventory is empty.")
        return
    data = [(i, n, q) for i, (n, q) in inventory.items()]
    df = pd.DataFrame(data, columns=["ID", "Name", "Quantity"])
    df.to_csv("inventory_data.csv", index=False)
    messagebox.showinfo("Exported", "Inventory saved as 'inventory_data.csv'")

tk.Button(root, text="Export Inventory", command=export_inventory).grid(row=15, column=0, columnspan=2, pady=5)

#BAR & SCATTER CHARTS#
def show_chart():
    if not inventory:
        messagebox.showerror("Error", "Inventory is empty.")
        return

    names = [n for n, _ in inventory.values()]
    qtys = [q for _, q in inventory.values()]
    ids = [i for i in inventory.keys()]

    # Create a figure with two charts side by side
    plt.figure(figsize=(10, 4))

    # Bar Chart
    plt.subplot(1, 2, 1)
    plt.bar(names, qtys, color='skyblue')
    plt.xlabel("Item Name")
    plt.ylabel("Quantity")
    plt.title("Bar Chart - Items vs Quantity")
    plt.xticks(rotation=45)

    # Scatter Chart
    plt.subplot(1, 2, 2)
    plt.scatter(ids, qtys, color='orange', s=100)
    plt.xlabel("Item ID")
    plt.ylabel("Quantity")
    plt.title("Scatter Chart - ID vs Quantity")
    plt.grid(True)

    plt.tight_layout()
    plt.show(block=False)

tk.Button(root, text="Show Chart", command=show_chart).grid(row=16, column=0, columnspan=2, pady=10)

#Initialize display#
refresh_display()
root.mainloop()


