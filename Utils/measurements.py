import psutil
import socket
import os
import time





def cpu_measurements() -> tuple:
    cpu_percentage = psutil.cpu_percent(interval=1)
    cpu_core_amount = psutil.cpu_count(logical=False)
    cpu_load_average = psutil.getloadavg()

    return (cpu_percentage, cpu_core_amount, cpu_load_average)

def ram_measurements() -> tuple:
    ram = psutil.virtual_memory()
    return (ram.total, ram.used, ram.available, ram.percent)

    

def disk_measurements(path=os.path.abspath(os.sep)) -> tuple:
    disk = psutil.disk_usage(path)
    return (disk.total, disk.used, disk.free, disk.percent)
    

def network_measurements() -> tuple:
    network = psutil.net_io_counters()
    if_addrs = psutil.net_if_addrs()
    interfaces = list(if_addrs)
    ip_address = {}
    for interface, addrs in if_addrs.items():
        for addr in addrs:
            if addr.family == socket.AF_INET and not addr.address.startswith("127."):
                ip_address.setdefault(interface, []).append(addr.address)
    bytes_sent = network.bytes_sent
    bytes_received = network.bytes_recv
    return (interfaces, ip_address, bytes_sent, bytes_received)

def uptime_measurements() -> int:
    uptime = int(time.time() - psutil.boot_time())
    
    return uptime
def temp_measurements() -> tuple:
    
    if not hasattr(psutil, "sensors_temperatures"): # added this check to ensure usability accross different OS
        return ()
    temperatures = psutil.sensors_temperatures()
    data_temp = []
    for name, entries in temperatures.items():
        
        for entry in entries:
            temp_dict = {}
            temp_dict["sensor"] = name
            temp_dict["label"] = entry.label or name
            temp_dict["current"] = entry.current
            temp_dict["high"] = entry.high
            temp_dict["critical"] = entry.critical
            data_temp.append(temp_dict)
            
    return tuple(data_temp)

if __name__ == "__main__":

    print("cpu",cpu_measurements())
    print("ram",ram_measurements())
    print("disk",disk_measurements(os.path.abspath(os.sep)))
    print("network",network_measurements())
    print("uptime",uptime_measurements())
    print("temp",temp_measurements())