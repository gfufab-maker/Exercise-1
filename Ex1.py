ice_cream_rating = int(input("How much do you enjoy ice cream between 0 and 10?"))
sleeping_rate = int(input("How much do you enjoy sleeping between 0 and 10?"))

first_name = str(input("What is your first name?"))
last_name = str(input("What is your last name?"))
my_name = str(first_name + " " + last_name)

happiness_rating = (ice_cream_rating + sleeping_rate) / 2

a = [ice_cream_rating, sleeping_rate, first_name, last_name, my_name, happiness_rating]
b = []
for i in a:
    b.append(type(i))

print(f"My name is {first_name} and I give eating ice cream a score of {ice_cream_rating} out of 10! \nI am {my_name} and my sleeping enjoyment rating is {sleeping_rate} / 10! \nBased on the factors above, my happiness rating is {happiness_rating} out of 10, or {happiness_rating*10} %!")
