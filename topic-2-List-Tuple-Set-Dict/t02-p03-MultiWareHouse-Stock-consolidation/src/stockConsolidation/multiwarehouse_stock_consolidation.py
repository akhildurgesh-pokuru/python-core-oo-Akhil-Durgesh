warehouseA = {   # ware house A items
    "SKU1": 10,
    "SKU2": 0,
    "SKU3": 5
    }

warehouseB = {   # ware house B items
    "SKU1": 4,
    "SKU3": 2,
    "SKU4": 9
}

merged_warehouse = {}  # dictionary to items by adding quantity 

for product in warehouseA:  # looping through ware house A and extracting each item
    if product in warehouseB:
        merged_warehouse[product] = warehouseA[product]+warehouseB[product]  # merging into merged warehouse dictionary by adding the quantity
    else:
        merged_warehouse[product] = warehouseA[product] 
    
for product in warehouseB:  # looping through ware house B
    if product not in warehouseA:   # chekcing weather items present in B are not in A
        merged_warehouse[product] = warehouseB[product]  # adding them into merged warehouse

threshold = 10

low_stock = [k for k,v in merged_warehouse.items() if v<= threshold]  # finding low stock items

print("Merged Stock: ",merged_warehouse)   
print("Low Stock: ",low_stock) 