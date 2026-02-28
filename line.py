def weeks_left_until_90(current_age):
    max_age=90
    weeks_per_year=52

    if current_age>=max_age:
        return "you've already reached 90 years old"

    years_left=max_age-current_age
    weeks_left=weeks_per_year * years_left

    return f"You have {weeks_left} weeks left."

age=int(input("Enter your age: "))
message=weeks_left_until_90(age)
print(message)
