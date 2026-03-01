# If-Else – decisions

hours_today = 4
if hours_today >= 6:
    print("Full speed – you're crushing it!")
elif hours_today >= 4:
    print("Solid progress – ramp up next week.")
else:
    print("Let's increase to 4+ hours!")

# For Loop – repeat over list (loop over data rows in DS)
skills = ["Python", "Pandas", "SQL"]
for skill in skills:
    print(f"Mastering: {skill}")

# While Loop (less common, but know it)
count = 1
while count <= 3:
    print(f"Day {count} of Week 1")
    count += 1

skill_to_learn = ["pandas", "probability & Statistics"]
skill_to_learn.insert(1, "machine learning")
for skills in skill_to_learn :
    if skills == "python":
        print("Core skill – priority!")
    elif skills == "pandas":
        print("great going with pandas")
    else :
        print("complete python in advanced level as soon as possible")

hours_today = int(input("enter a number : "))
if hours_today>=10:
    print("dont lie")
elif hours_today<=5:
    print("great going! keep it up")
elif hours_today<=2:
    print("go suck your own ass")
else :
    print("nothing can suppress you")
