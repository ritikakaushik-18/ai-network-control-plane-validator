import ipaddress

class Router:
    def __init__(self, name):
        self.name = name
        self.interfaces = {}
        self.routes = []

    def add_interface(self, name, ip_cidr):
        self.interfaces[name] = ipaddress.ip_interface(ip_cidr)

    def add_route(self, destination, next_hop):
        self.routes.append({
            "destination": ipaddress.ip_network(destination),
            "next_hop": next_hop
        })
