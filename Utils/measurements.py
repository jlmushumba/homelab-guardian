import psutil
import socket
import os
import time
import datetime

UNITS = ("B", "KiB", "MiB", "GiB", "TiB", "PiB")
def bytes2human(n):
    for unit in UNITS:
        if abs(n) < 1024.0 or unit == "PiB":
            return f"{n:.2f} {unit}" if unit != "B" else f"{int(n)} B"
        n /= 1024.0

def cpu_measurements():
    cpu_percentage = psutil.cpu_percent(interval=1)
    cpu_core_amount = psutil.cpu_count()
    cpu_load_average = psutil.getloadavg()

    return cpu_percentage, cpu_core_amount, cpu_load_average

def ram_measurements():
    ram_total = psutil.virtual_memory().total
    ram_used = psutil.virtual_memory().used
    ram_available = psutil.virtual_memory().available
    ram_usage_percentage = psutil.virtual_memory().percent

    return bytes2human(ram_total), bytes2human(ram_used), bytes2human(ram_available), ram_usage_percentage

def disk_measurements():
    path = os.path.abspath(os.sep)

    disk_total = psutil.disk_usage(path).total
    disk_used = psutil.disk_usage(path).used
    disk_free = psutil.disk_usage(path).free
    disk_usage_percentage = psutil.disk_usage(path).percent

    return bytes2human(disk_total), bytes2human(disk_used), bytes2human(disk_free), disk_usage_percentage

def network_measurements():
    interfaces = [i for i in psutil.net_io_counters(pernic=True).keys()]
    ip_address = {}
    for interface, addrs in psutil.net_if_addrs().items():
        for addr in addrs:
            if addr.family == socket.AF_INET and not addr.address.startswith("127."):
                ip_address[interface] = addr.address
    bytes_sent = psutil.net_io_counters(pernic=False, nowrap=True).bytes_sent
    bytes_received = psutil.net_io_counters(pernic=False, nowrap=True).bytes_recv
    return interfaces, ip_address, bytes2human(bytes_sent), bytes2human(bytes_received)

def uptime_measurements():
    uptime = int(time.time() - psutil.boot_time())
    # return str(datetime.timedelta(seconds=uptime))
    return uptime
def temp_measurements():
    temperatures = psutil.sensors_temperatures()
    if not temperatures:
        return "Can't read any temperatures"
    for name, entries in temperatures.items():
        print(name)
        for entry in entries:
            line = "{:<20} {}°C (high = {} °C critical = {} °C)".format(
                entry.label or name,
                entry.current,
                entry.high,
                entry.critical
            )
            print(line)


print("cpu",cpu_measurements())
print("ram",ram_measurements())
print("disk",disk_measurements())
print("network",network_measurements())
print("uptime",uptime_measurements())
print("temp",temp_measurements())