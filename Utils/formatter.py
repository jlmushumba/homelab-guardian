UNITS = ("B", "KiB", "MiB", "GiB", "TiB", "PiB")
def bytes2human(n):
    for unit in UNITS:
        if abs(n) < 1024.0 or unit == "PiB":
            return f"{n:.2f} {unit}" if unit != "B" else f"{int(n)} B"
        n /= 1024.0