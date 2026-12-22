import ipaddress
def desc(cidr):
    net = ipaddress.ip_network(cidr)
    total = net.num_addresses
    usable = total - 5
    first = net[0]
    last = net[-1]
    print(f"Network: {net}")
    print(f"Total: {total}")
    print(f"AWS usable:{usable}")
    print(f"First:{first} Last:{last}")


cidr = ["10.0.0.0/16", "10.0.0.0/23", "10.0.0.0/24"]
for c in cidr:
    desc(c)
    