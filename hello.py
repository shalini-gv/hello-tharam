from datetime import date

name = "SHALINI GV"
about = "I am a curious beginner learning to code during my internship."
goals = [
    "Python basics and problem solving",
    "simple code","execute it faster",
    "Building a small project from start to finish",
]

today = date.today()
target = date(2026, 12, 5)
days_left = (target - today).days

print("=" * 40)
print(f"Hello, I'm {name}!")
print("=" * 40)
print(about)
print()
print("Things I want to learn in this internship:")
for number, goal in enumerate(goals, start=1):
    print(f"  {number}. {goal}")
print()
print(f"Today's date: {today.strftime('%d %B %Y')}")
print(f"Days until 5th December 2026: {days_left}")
print("=" * 40)
