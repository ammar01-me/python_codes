import random


charecter="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890234567890!@#$%^&*()<>?/[]{|}.,"
print("It genrate the random passward")
n = int(input("Enter the len of the passward >.."))
passward = "".join(random.sample(charecter,n))

print(passward)