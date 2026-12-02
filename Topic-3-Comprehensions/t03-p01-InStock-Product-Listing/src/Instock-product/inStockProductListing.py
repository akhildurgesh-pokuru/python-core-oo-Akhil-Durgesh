
store = [     #storage of list of items
    {"name": "laptop", "stock": 5},   #laptop with 5 quantity
    {"name": "mouse", "stock": 12},   #mouse with 5 quantity
    {"name": "webcam", "stock": 0}    #webcam with 0 quantity
]

storefront = [item["name"].upper() for item in store if item["stock"] == 0]  #checks for the item which has 0 quantity

print(storefront)  #prints item which has 0 quantity