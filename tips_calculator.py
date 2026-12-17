import csv
import sys
from fractions import Fraction

# Distribute tips using whole pennies
def distribute_tips(team, budget):

    weights = [Fraction(str(e["weighted_points"])) for e in team]
    total = sum(weights)

    if total <= 0:
        raise ValueError("Department needs positive weighted points")

    # Calculate each employee's share
    shares = [budget * w / total for w in weights]
    pennies = [int(s) for s in shares]

    # Calculate remaining pennies
    remaining = budget - sum(pennies)

    # Distribute remaining pennies fairly
    order = sorted(range(len(team)),
                   key=lambda i: shares[i] - pennies[i],
                   reverse=True)

    for i in order[:remaining]:
        pennies[i] += 1

    # Save individual tips in pounds
    for employee, amount in zip(team, pennies):
        employee["individual_tips"] = f"{amount / 100:.2f}"

    return sum(pennies)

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

# Get input file from the command line
if len(sys.argv) > 1:
    input_file = sys.argv[1]
else:
    input_file = "employees.csv"

# Initialise department totals
kitchen_points = 0
foh_points = 0

# Read employee data from the CSV file
with open(input_file, "r", encoding="utf-8", newline="") as file:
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
# Convert monthly tips into pennies
total_pennies = round(total_tips * 100)

# Divide tips between departments
kitchen_budget = (total_pennies * 40 + 50) // 100
foh_budget = total_pennies - kitchen_budget

# Group employees by department
kitchen_team = [e for e in employees
                if e["department"] == "Kitchen"]

foh_team = [e for e in employees
            if e["department"] == "Front of House"]

# Distribute individual tips
kitchen_paid = distribute_tips(kitchen_team, kitchen_budget)
foh_paid = distribute_tips(foh_team, foh_budget)

# Display individual results
print("\nIndividual Employee Tips")

for employee in employees:
    print(f"{employee['name']}: £{employee['individual_tips']}")

# Check final totals
print(f"\nKitchen total: £{kitchen_paid / 100:.2f}")
print(f"Front of House total: £{foh_paid / 100:.2f}")
print(f"Total distributed: £{(kitchen_paid + foh_paid) / 100:.2f}")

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
with open("results.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(employees)

print("\nResults successfully saved to results.csv")

