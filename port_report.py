# port_report.py
# A port report.

start = int(input("Start port: "))
end = int(input("End port: "))

count = 0
for port in range(start, end + 1):
    count = count + 1
    if port <= 1023:
        print(f"{port}: system")
    elif port <= 49151:
        print(f"{port}: user")
    else:
        print(f"{port}: dynamic")

print(f"Ports checked: {count}")