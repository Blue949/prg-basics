countries = [
{"name":"Poland", "population":38000000},
{"name":"Canada", "population":40700000},
{"name":"USA", "population":349900000},
{"name":"Ireland", "population":5400000},
{"name":"Switzerland", "population":9000000}
]

print("COUNTRY  POPULATION")

x = len(countries)
y = 0
while x > 0:
    print(countries[y]['name'], end="   ")
    print(countries[y]['population'])
    y = y + 1
    x = x - 1