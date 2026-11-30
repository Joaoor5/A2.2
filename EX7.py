preus1 = {'pa': 1.2, 'llet': 0.9}
preus2 = {'formatge': 2.5, 'pa': 1.1}

preus = {**preus1, **preus2}

print(preus)


stock1 = {'pa': 10, 'llet': 5}
stock2 = {'formatge': 3, 'pa': 4}

stock = stock1.copy()

for producto in stock2:
    stock[producto] = stock.get(producto, 0) + stock2[producto]

print(stock)