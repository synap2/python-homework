# Q1 + 2
user_name = input(' Enter your name ')
print('hello',user_name)
 
user_surname = input(' Whats your surname? ')
print('hello', user_name, user_surname)
 
# Q3
number1 = input(' Give me a number ')
number1 = float(number1)
number2 = input(' Give me another number' )
number2 = float(number2)
result = (number1 + number2)
print(result)
 
#Q4
num1 = input('give me a number')
num1 = float(num1)
num2 = input('give me a second number')
num2 = float(num2)
num3 = input('give me a third number')
num3 = float(num3)
result = ((num1 + num2)*num3)
print('The answer is', result)
 
#Q5
pizzahave = input('How  many slices of pizza do you have?')
pizzahave = float(pizzahave)
pizzaeaten = input('how many slices of pizza have you eaten?')
pizzaeaten = float(pizzaeaten)
result = (pizzahave - pizzaeaten)
print(result, 'slices are left')
 
#Q6
name = input(' What is your name? ')
age = input(' How old are you right now? ')
age = float(age)
result = age+1
print('Hello', name, 'next year you will be', age + 1)
 
#Q7
bill = input(' What is the total price of this bill? ')
bill = float(bill)
dinner = input(' How many of you have eaten dinner here today? ')
dinner = float(dinner)
result = bill / dinner
print('each person must pay', result)
 
#Q8
days = input(' give me a random amount of days, I will tell you how many hours, minutes and secons are in the amount of days you tell me' )
days = float(days)
hours = days *24
minutes = hours *60
seconds = minutes *60
print(' in', days,' days there is ', hours, 'hours', minutes, 'minutes', seconds, 'seconds')
 
#Q9
kilo = input(' give me a a number i will translate it from kilograms to pounds')
kilo = float(kilo)
result = kilo*2.204
print(result)