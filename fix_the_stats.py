# fix_the_stats.py
# Count failed logins and the average session length.

events = ["FAILED", "SUCCESS", "FAILED", "SUCCESS", "SUCCESS"]
minutes = [30, 30, 0, 15, 45]

# BUG 1: failed = 0 was inside the loop, so it reset every time.
# Fix: set the counter to 0 once, before the loop.
failed = 0
for event in events:
    if event == "FAILED":
        failed += 1
print(f"Failed logins: {failed}")

# BUG 2: total and count were checked wrong, we must skip value == 0, not total.
# Fix: check if value > 0 to skip the 0-minute session.
total = 0
count = 0
for value in minutes:
    if value > 0:
        total += value
        count += 1

# BUG 3: print was inside the loop, so it repeated.
# Fix: print once, after the loop.
# BUG 4: // gives 30, / gives 30.0 as required.
# Fix: use / for the average.
print(f"Average session: {total / count} minutes")

# BUG 5: range(1, 4) stops at 3, it never prints Level 4.
# Fix: range(1, 5) stops at 5, so it prints 1,2,3,4.
for level in range(1, 5):
    print(f"Level {level}")