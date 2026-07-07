# ==========================================
# BMI & Health-Band Classifier for Wellness Camp
# ==========================================

# 1. Initialize counters to track participants throughout the day
underweight_count = 0
normal_count = 0
overweight_count = 0
obese_count = 0

print("=== Corporate Wellness Camp Screening System ===")
print("Type 'exit' as the participant name to close the day and print the summary.\n")

# 2. Start a continuous loop for the registration desk
while True:
    # Ask for participant's name to manage the queue
    name = input("Enter participant name (or type 'exit'): ").strip()
    
    # Check if the user wants to end the day
    if name.lower() == 'exit':
        break
        
    # 3. Read Input Data & Handle Errors Safely
    try:
        weight = float(input(f"Enter weight for {name} (in kg): "))
        height_input = float(input(f"Enter height for {name} (in cm or meters): "))
    except ValueError:
        print("❌ Error: Please enter valid numbers for weight and height.\n")
        continue

    # 4. Watch-out Solution: Normalize height to meters automatically
    # If the user enters a number greater than 3, they definitely entered centimeters.
    if height_input > 3.0:
        height_m = height_input / 100.0
    else:
        height_m = height_input

    # 5. Watch-out Solution: Prevent division by zero or negative/unrealistic heights
    if height_m <= 0 or weight <= 0:
        print("❌ Error: Height and weight must be greater than zero.\n")
        continue

    # 6. The Math: Compute BMI
    bmi = weight / (height_m ** 2)
    # Rounding to 1 decimal place as requested by the brief
    bmi_rounded = round(bmi, 1)

    # 7. Conditionals: Assign strict, consistent health band boundaries
    if bmi_rounded < 18.5:
        band = "Underweight"
        underweight_count += 1
    elif 18.5 <= bmi_rounded <= 24.9:
        band = "Normal Weight"
        normal_count += 1
    elif 25.0 <= bmi_rounded <= 29.9:
        band = "Overweight"
        overweight_count += 1
    else:
        band = "Obese"
        obese_count += 1

    # 8. Output results for the individual participant
    print(f"\n--- Screening Result for {name} ---")
    print(f"Calculated BMI : {bmi_rounded}")
    print(f"Assigned Band  : {band}")
    print(f"Route to       : {band} Counselor Desk")
    print("-" * 35 + "\n")


# ==========================================
# END OF DAY SUMMARY (Triggered when 'exit' is typed)
# ==========================================
print("\n" + "="*40)
print("             FINAL DAY SUMMARY             ")
print("="*40)
print(f"Total Underweight Participants : {underweight_count}")
print(f"Total Normal Weight Participants: {normal_count}")
print(f"Total Overweight Participants  : {overweight_count}")
print(f"Total Obese Participants       : {obese_count}")
print(f"Total Total Screened Today     : {underweight_count + normal_count + overweight_count + obese_count}")
print("="*40)
print("System safely closed. Have a great evening!")