# 60wap to enetr time in minutes and print it in the hr and minutes format.
minutes = int(input("Enter time in minutes: "))


hours = minutes // 60
remaining_minutes = minutes % 60

print("Time is:", hours, "hours and", remaining_minutes, "minutes")
