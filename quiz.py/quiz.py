from questions import questions  # ✅ importing questions from separate file

print("\n💡 Welcome to the Lifestyle Risk Checker!\nLet's answer 5 quick questions to see your risk level.\n")

total_score = 0

for q in questions:
    print(f"\n{q['question']}")
    for i, opt in enumerate(q["options"]):
        print(f"  {i+1}. {opt}")
    
    while True:
        try:
            choice = int(input("Enter option number: ")) - 1
            if 0 <= choice < len(q["options"]):
                break
            else:
                print("⚠️ Please choose a valid option number.")
        except:
            print("⚠️ Please enter a number.")

    total_score += q["scores"][choice]

# Show risk result
print("\n🔍 Calculating your health risk...\n")

if total_score <= 30:
    risk_level = "🟢 Low Risk – Keep it up!"
    tips = [
        "✅ Continue regular exercise and healthy diet.",
        "💧 Stay hydrated and sleep 7–8 hours daily.",
        "🧘‍♂️ Manage stress with meditation or hobbies."
    ]
elif total_score <= 60:
    risk_level = "🟡 Moderate Risk – Some habits need improvement."
    tips = [
        "🏃‍♀️ Increase your physical activity to 3–5x/week.",
        "🍎 Eat more whole foods and reduce fried/sugary items.",
        "🛌 Try to get consistent sleep and avoid screens before bed."
    ]
else:
    risk_level = "🔴 High Risk – Consider lifestyle changes ASAP."
    tips = [
        "🚭 Quit smoking and reduce junk food intake.",
        "🚶 Start light daily activity like 30-min walks.",
        "🥗 Add more vegetables, fruits, and water to your diet."
    ]

print(f"🎯 Your Risk Score: {total_score}/100")
print(f"📊 Risk Level: {risk_level}\n")

print("💡 Here are 3 tips for you:")
for tip in tips:
    print(" -", tip)

print("\n✅ Done! Stay healthy!")
