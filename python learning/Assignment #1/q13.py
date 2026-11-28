# Q13. Guessing game checker. Write check_guesses(secret, guesses, max_tries=5). Loop
# through the guesses list; if a guess matches within max_tries, return "Won in N tries".
# Otherwise return "Lost, the number was " plus the secret.
# Test: check_guesses(7, [3, 9, 7]) → 'Won in 3 tries' · check_guesses(7, [1, 2, 3, 4, 5, 7]) →
# 'Lost, the number was 7'



def check_guesses(secret: int, guesses: list[int], max_tries: int = 5) -> str:
  for attempt, guess in enumerate(guesses[:max_tries], start=1):
    if guess == secret:
      return f"Won in {attempt} tries"

  return f"Lost, the number was {secret}"


if __name__ == "__main__":
  print(check_guesses(7, [3, 9, 7]))  
  print(check_guesses(7, [1, 2, 3, 4, 5, 7]))  