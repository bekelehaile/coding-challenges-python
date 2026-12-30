def fizzbuzz(n):
    return "FizzBuzz"* (n % 3 == 0 and n % 5 == 0 ) + "Fizz"* ( n % 3 == 0 ) + "Buzz"* (n % 5 == 0)


print(fizzbuzz(5))