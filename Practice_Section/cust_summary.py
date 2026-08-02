cust_names = ["John", "Denny", "Marco"]
bill = [200, 500, 600]

print("All Customers:")

for idx, name in enumerate(cust_names, start=1):
    print(f"{idx} : {name}")


print("Customer Details:")
for i,j in zip(cust_names,bill):
    print(f"{i} paid {j}")