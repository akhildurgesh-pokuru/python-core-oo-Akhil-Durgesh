coordinates = [
    (13.08, 80.27),
    (13.00, 80.20),
    (12.97, 80.22)
]

start = coordinates[0]
end = coordinates[-1]

latitude = [lat for lat,lon in coordinates]
longitude = [lon for lat,lon in coordinates]


bounding_box = [
    min(latitude),
    max(latitude),
    min(longitude),
    max(longitude)
]

print("Start: ",start)
print("End: ",end)
print(bounding_box)

try:
    start[0] = 45.0
except TypeError as e:
    print("Tupple modification error: ",e)

