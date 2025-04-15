def format_data(data):
    # Function to format data for analysis
    return [str(item).strip() for item in data]

def validate_ip(ip_address):
    # Function to validate IP address format
    import re
    pattern = r'^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$'
    return re.match(pattern, ip_address) is not None

def calculate_subnet_mask(cidr):
    # Function to calculate subnet mask from CIDR notation
    if not (0 <= cidr <= 32):
        raise ValueError("CIDR must be between 0 and 32")
    mask = (0xffffffff >> (32 - cidr)) << (32 - cidr)
    return f"{(mask >> 24) & 0xff}.{(mask >> 16) & 0xff}.{(mask >> 8) & 0xff}.{mask & 0xff}"

def log_message(message):
    # Function to log messages to the console
    import datetime
    timestamp = datetime.datetime.now().isoformat()
    print(f"{timestamp} - {message}")