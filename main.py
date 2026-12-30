import json
import datetime
import platform

from Utils.measurements import (
    cpu_measurements,
    ram_measurements,
    disk_measurements,
    temp_measurements,
    network_measurements,
    uptime_measurements
    )

def collect_measurements():
    collected_data = {}

    # cpu

    cpu_percentage, cpu_core_amount, cpu_load_average = cpu_measurements()
    cpu = {
            "cpu_usage_percentage" :cpu_percentage,
            "cpu_core_amount" :cpu_core_amount,
            "cpu_load_average" :cpu_load_average
        }
    collected_data["cpu"] = cpu

    # ram

    ram_total, ram_used, ram_available, ram_percent = ram_measurements()
    ram = {
        "ram_total_bytes": ram_total,
        "ram_used_bytes": ram_used,
        "ram_available_bytes": ram_available,
        "ram_percent": ram_percent
    }

    collected_data["ram"] = ram

    # disk

    disk_total, disk_used , disk_free, disk_percent = disk_measurements()

    disk = {
        "disk_total_bytes": disk_total,
        "disk_used_bytes": disk_used,
        "disk_free_bytes": disk_free,
        "disk_percent": disk_percent
    }

    collected_data["disk"] = disk

    #network

    interfaces, ip_address, bytes_sent, bytes_received = network_measurements()

    network = {
        "network_interfaces": interfaces,
        "ip_address": ip_address,
        "bytes_sent": bytes_sent,
        "bytes_received": bytes_received
    }
    collected_data["network"] = network

    # uptime

    uptime_seconds = uptime_measurements()

    uptime = {
        "uptime_seconds": uptime_seconds
    }

    collected_data["uptime"] = uptime

    # temps

    temp_measurement = temp_measurements()

    temperature = {
        "temperatures": temp_measurement
    }

    collected_data["temperatures"] = temperature

    #os name

    collected_data["hostname"] = platform.node()

    #operating system


    collected_data["operating_system"] = platform.system()
    
    # time stamp

    collected_data["time_stamp"] = datetime.datetime.now(datetime.timezone.utc).isoformat()


    return collected_data


if __name__ == "__main__":
    data = collect_measurements()
    # print(data)
    print(json.dumps(data, indent=4))