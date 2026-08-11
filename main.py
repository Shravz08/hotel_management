# Hotel management system 
# room section - AC, Non AC 
# meal section - Veg, non veg 
dict = {}
print("Welcome to Hotel Prisma")
print("1. Room booking")
print("2. Meal")
reason = input()
if reason == "1":
    print("AC or non AC room are you preferring")
else:
    print("Veg and non veg meals are available")

class hotel:
    def __init__(self,room = None, meal = None):
        self.room = room
        self.meal = meal
h1 = hotel() 
print("Enter your room preference")
room_pref = input()
print("Enter your meal preference")
meal_pref = input()
print("Your room preference is: ", room_pref)
print("Your meal preference is: ", meal_pref)

print("Thank you for choosing Hotel Prisma. We hope you have a pleasant stay!")
print("Please provide your feedback on our services")
print("1. Excellent")
print("2. Good")
print("3. Average")
feedback = input()
if feedback == "1":
    print("Thank you for your feedback! We are glad you had an excellent experience.")
elif feedback == "2":
    print("Thank you for your feedback! We appreciate your input and will strive to improve.")
elif feedback == "3":
    print("Thank you for your feedback! We will work on improving our services.")
else:
    print("Invalid input. Please provide feedback using the options provided.")
print("We value your feedback and will use it to enhance our services. Have a great day!")
print("Would you like to make another booking or meal order? (yes/no)")
another_booking = input()
if another_booking.lower() == "yes":
    print("Please restart the program to make another booking or meal order.")
else:
    print("Thank you for choosing Hotel Prisma. We look forward to serving you again!")
print("Goodbye!")
print("Please rate your overall experience with Hotel Prisma on a scale of 1 to 5, with 5 being the best.")
overall_rating = input()
if overall_rating == "5":
    print("Thank you for your excellent rating! We are thrilled to hear that you had a great experience.")
elif overall_rating == "4":
    print("Thank you for your good rating! We appreciate your feedback and will continue to improve our services.")
elif overall_rating == "3":
    print("Thank you for your average rating! We will take your feedback into consideration and work on enhancing our services.")
elif overall_rating == "2":
    print("Thank you for your rating! We apologize for any inconvenience caused and will strive to improve our services.")
elif overall_rating == "1":
    print("Thank you for your rating! We apologize for any inconvenience caused and will strive to improve our services.")
else:
    print("Invalid input. Please provide a rating using the options provided.")
print("We value your feedback and will use it to enhance our services. Have a great day!")
print("Thank you for choosing Hotel Prisma. We look forward to serving you again!")
print("Goodbye!")
print(h1.room)
print(h1.meal)
print("Please provide your contact information for future promotions and offers.")
email = input("Enter your email address: ")
phone = input("Enter your phone number: ")  
dict[email] = phone
print("Thank you for your contact information. We will keep you updated with our latest offers and promotions.")
print("Email:", email)
print("Phone:", phone)
print("Your contact information has been saved successfully.")
print("We value your privacy and will not share your contact information with any third parties.")
print("Thank you for choosing Hotel Prisma. We look forward to serving you again!")
print("Goodbye!")
print(dict)