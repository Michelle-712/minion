age = 3
if age >= 4:
    print("You are legible to start schooling")
else:
    print("You are not legible to start schooling")

temperature = int(input("What is the current temperature"))
if temperature > 30:
    print("it is a hot day")
else:
    print("it is a cold day")

age = float(input("What is your age?"))
if age >= 18:
    print("you are ligible to vote")
else:
    print("you are not ligible to vote")

score = 55
if score >= 80 and score <= 100:
    print("You have grade A")
elif score >= 65 and score <80:
    print("you have grade B")
elif score >= 50 and score <65:
    print("you have grade C")
elif score >=30 and score <50:
    print("you have grade D")
elif score >= 0 and score <30:
    print("you have grade E")
else:
    print("please enter a number between 0 and 100")

weight = float(input("what is your weight?"))
height =float(input("what is your height?"))
bmi = weight / (height ** 2)
print (bmi)
if bmi < 18.5:
    print ("you are underweight")
if bmi >= 18.5 and bmi <= 25:
    print ("you are normal")
if bmi >= 25 and bmi <= 29.9:
    print ("you are overweight")
if bmi >= 30:
    print ("you are obese")