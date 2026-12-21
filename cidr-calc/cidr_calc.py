import ipaddress
cidr = input("CIDR: ")
net = ipaddress.ip_network(cidr)
total = net.num_addresses
usable = total - 5
first = net[0]
last = net[-1]
print(f"Network: {net}")
print(f"Total: {total}")
print(f"AWS usable:{usable}")
print(f"First:{first} Last:{last}")
