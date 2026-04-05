import random
import time

# -------------------------------
# 🎨 LOADING ANIMATION
# -------------------------------
def loading(text):
    print("\n" + text, end="")
    for _ in range(3):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print("\n")


# -------------------------------
# 🧠 BURNOUT DETECTOR
# -------------------------------
def detect_burnout(study_hours, sleep_hours, stress):
    if study_hours >= 7 and sleep_hours <= 5:
        return "High Burnout 😫"
    elif stress >= 7:
        return "Medium Burnout 😓"
    else:
        return "Low Burnout 😊"


# -------------------------------
# 📅 STUDY PLANNER
# -------------------------------
def generate_plan(days, subjects):
    plan = ""
    subjects = [s.strip() for s in subjects]

    per_day = max(1, len(subjects) // days)
    index = 0

    for d in range(1, days + 1):
        todays = subjects[index:index + per_day]
        if not todays:
            break
        plan += f"📌 Day {d}: {', '.join(todays)}\n"
        index += per_day

    return plan


# -------------------------------
# 💡 MOTIVATION
# -------------------------------
def motivational_message():
    messages = [
        "You’re stronger than your excuses 💪",
        "Consistency beats motivation 🚀",
        "Focus now, relax later 🎯",
        "Small progress is still progress 🌱",
        "Success is built daily 📈"
    ]
    return random.choice(messages)


# -------------------------------
# 🛑 BREAK SUGGESTIONS
# -------------------------------
def break_suggestion(burnout):
    if "High" in burnout:
        return "⚠️ Take a 30–60 min break + proper sleep!"
    elif "Medium" in burnout:
        return "⚡ Take short 10–15 min breaks between study sessions."
    else:
        return "✅ Maintain your current routine 👍"


# -------------------------------
# 🎯 MAIN CHATBOT
# -------------------------------
def chatbot():
    print("======================================")
    print("🤖 AI STUDY ASSISTANT")
    print("======================================\n")

    name = input("👤 Enter your name: ")

    subjects = input("📚 Enter subjects (comma separated): ").split(",")

    days = int(input("📅 Days left for exam: "))
    study_hours = int(input("⏳ Study hours per day: "))
    sleep_hours = int(input("😴 Sleep hours per day: "))
    stress = int(input("😰 Stress level (1-10): "))

    loading("🔍 Analyzing your data")

    burnout = detect_burnout(study_hours, sleep_hours, stress)

    loading("📊 Generating your study plan")

    plan = generate_plan(days, subjects)

    print("======================================")
    print(f"👤 Student: {name}")
    print("======================================")

    # 🧠 Burnout Result
    print(f"\n🧠 Burnout Level: {burnout}")

    # Advice
    print(f"💬 Advice: {break_suggestion(burnout)}")

    # Study Plan
    print("\n📅 YOUR STUDY PLAN:")
    print("--------------------------------------")
    print(plan)

    # Motivation
    print("💡 Motivation:", motivational_message())

    print("\n======================================")
    print("✨ Stay consistent. You’ve got this!")
    print("======================================\n")


# -------------------------------
# ▶️ RUN PROGRAM
# -------------------------------
chatbot()