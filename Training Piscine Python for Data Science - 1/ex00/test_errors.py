from give_bmi import give_bmi, apply_limit

print("=== Test 1: Different list sizes ===")
height = [2.71, 1.15, 1.80]
weight = [165.3, 38.4]
bmi = give_bmi(height, weight)
print(f"Result: {bmi}\n")

print("=== Test 2: Invalid type (string) ===")
height = [2.71, "1.15"]
weight = [165.3, 38.4]
bmi = give_bmi(height, weight)
print(f"Result: {bmi}\n")

print("=== Test 3: Valid case ===")
height = [1.75, 1.65]
weight = [70, 55]
bmi = give_bmi(height, weight)
print(f"BMI: {bmi}")
print(f"Above 23: {apply_limit(bmi, 23)}\n")

print("=== Test 4: Invalid limit type ===")
bmi = [22.5, 20.2]
result = apply_limit(bmi, 23.5)
print(f"Result: {result}\n")
