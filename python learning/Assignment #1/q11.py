
# Q11. Monthly expenses (*args and a default). Write total_expense(*amounts,
# budget=5000) that returns a tuple of (total, money left, "Within budget" or "Over
# budget").
# Test: total_expense(1200, 800, 2500) → (4500, 500, 'Within budget') · total_expense(3000,
# 2500) → (5500, -500, 'Over budget')


def total_expense(*amounts, budget=5000) -> tuple:
  total = sum(amounts)
  money_left = budget - total
  status = "Within budget" if total <= budget else "Over budget"
  return (total, money_left, status)


if __name__ == "__main__":
  print(total_expense(1200, 800, 2500)) 
  print(total_expense(3000, 2500))  