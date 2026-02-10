def hello_world():
    print("Hello World")
hello_world()
def salutation(Name):
    print(f"Good Morning {Name}")
salutation('Larson')
salutation('Lara')
def intro(lastname,age):
    print(f"My name is {lastname} and i am {age} years old")
intro('Ruto',20)
intro('lenzen',22)
def sum_numbers(no1,no2):
    total = no1 + no2
    print(total)
sum_numbers(5,4)
def multiply(no1,no2):
    results = no1 * no2
    return results
print(multiply(5,4))
def check_number(number1):
    if number1 < 0:
        return "The number is negative"
    elif number1 > 0:
        return "The number is positive"
    else:
        return "the number is zero"
print(check_number(-3))
def calculate_bmi(height,weight):
   calculate_bmi = weight / (height * height)
   return calculate_bmi
print(calculate_bmi(2,80))
if calculate_bmi <= 18.5:
    print("underweight")
elif calculate_bmi >=18.6 and calculate_bmi <= 24.9:
    print("normal weight")
elif calculate_bmi >= 25 and calculate_bmi <=29.9:
    print("overweight")
elif calculate_bmi >= 30:
    print("obese")


