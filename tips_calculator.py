import csv

# Validate monthly tips entered by the user
def get_monthly_tips():
    while True:
        try:
            total_tips = float(input("Enter total monthly tips (£): "))

            if total_tips < 0:
                print("Error: Tips cannot be negative.")
            else:
                return total_tips

        except ValueError:
            print("Error: Please enter a valid number.")

# Initialise department totals
kitchen_points = 0
foh_points = 0

# Read employee data from the CSV file
with open("employees.csv", "r", encoding="utf-8", newline="") as file:
    employees = list(csv.DictReader(file))

    for employee in employees:

        # Calculate weighted points for each employee
        points = int(employee["points"])
        hours = float(employee["hours_worked"])

        weighted_points = points * hours
        employee["weighted_points"] = weighted_points

        # Separate points by department
        if employee["department"] == "Kitchen":
            kitchen_points += weighted_points
        elif employee["department"] == "Front of House":
            foh_points += weighted_points

        print(employee["name"], weighted_points)

# Display total weighted points
print("Kitchen total points:", kitchen_points)
print("Front of House total points:", foh_points)

# Enter total monthly tips
total_tips = get_monthly_tips()

# Calculate tips for each department
kitchen_tips = total_tips * 0.40
foh_tips = total_tips * 0.60

# Display department tips
print(f"Kitchen tips: £{kitchen_tips:.2f}")
print(f"Front of House tips: £{foh_tips:.2f}")

# Calculate the value of each weighted point
kitchen_point_value = kitchen_tips / kitchen_points
foh_point_value = foh_tips / foh_points

# Display the value of each point
print(f"Kitchen point value: £{kitchen_point_value:.4f}")
print(f"Front of House point value: £{foh_point_value:.4f}")

# Calculate individual employee tips
print("\nIndividual Employee Tips")

for employee in employees:

    if employee["department"] == "Kitchen":
        individual_tips = employee["weighted_points"] * kitchen_point_value

    elif employee["department"] == "Front of House":
        individual_tips = employee["weighted_points"] * foh_point_value

    else:
        continue

    employee["individual_tips"] = round(individual_tips, 2)

    print(f"{employee['name']}: £{individual_tips:.2f}")

# Export employee results to a CSV file
with open("results.csv", "w", newline="", encoding="utf-8") as file:

    fields = [
        "employee_id",
        "name",
        "department",
        "position",
        "points",
        "hours_worked",
        "weighted_points",
        "individual_tips"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(employees)

print("\nResults successfully saved to results.csv")

