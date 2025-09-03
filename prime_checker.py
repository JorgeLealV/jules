import math

def is_prime(number):
  """
  Checks if a number is prime.

  Args:
    number: An integer.

  Returns:
    True if the number is prime, False otherwise.
  """
  if number <= 1:
    return False
  if number == 2:
    return True
  if number % 2 == 0:
    return False
  for i in range(3, int(math.sqrt(number)) + 1, 2):
    if number % i == 0:
      return False
  return True

if __name__ == "__main__":
  num = 17
  if is_prime(num):
    print(f"{num} is a prime number.")
  else:
    print(f"{num} is not a prime number.")

  num = 18
  if is_prime(num):
    print(f"{num} is a prime number.")
  else:
    print(f"{num} is not a prime number.")
