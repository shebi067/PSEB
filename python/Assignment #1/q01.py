

# Write split_bill(total, people, tip_percent=10) that adds the tip and returns
# each person’s share, rounded to 2 decimals.
# Test: split_bill(3000, 4) → 825.0 · split_bill(2500, 3, 0) → 833.33


def split_bill(total, people,tip_percent=10):
    total_withtip = total * (1 + tip_percent /100  )
    return round  (total_withtip /people, 2)

print(int(split_bill(3000,4)))
print(int(split_bill(2500,3,0)))


