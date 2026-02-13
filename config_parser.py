from router import Router

def parse_config(file_content):
    router = Router("R1")
    lines = file_content.split("\n")

    for i in range(len(lines)):
        line = lines[i].strip()

        if line.startswith("interface"):
            interface_name = line.split()[1]
            ip_line = lines[i+1].strip()
            ip = ip_line.split()[2]
            router.add_interface(interface_name, ip)

        if line.startswith("ip route"):
            parts = line.split()
            destination = parts[2]
            next_hop = parts[3]
            router.add_route(destination, next_hop)

    return router
