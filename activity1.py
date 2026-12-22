print("===Smart school day planner===")
print("Answer 3 quick quistion and I will plan your day!/\n")

day  =input("what day is it? (monday to sunday): ").strip().capitalize()
weather  = input("what is the weather?(sunny/rainy/cloudy): ").strip().lower()
homework = input("is your homework done? (yes/no): ").strip().lower()

print()
print(f"===Your plan for {day}===")
print("-" * 35)

if day in("Saturday","Sunday"):
    print("Day type     :Weekend - enjoy your free time!")
elif day == "Monday":
    print("Day type      :First day of the week. Pack your weekly planner.")
elif day == "Friday":
    print("Day type      :Last school day. Return library books today.")
elif day in ("Tuesday","Wednesday","Thursday"):
    print("Day type      :Regular school day. stay focused!")
else:
    print("Day type     :Day not recognized. please check the spelling.")

if weather =="Sunny" and homework =="yes:"
    print("After school: head to the park - great weather and homework is done!")

if weather == "rainy" or weather == "cloudy":
    print("Weather tip : Pack your umbrella - it may get wet outside.")

if not (homework == "yes"):
    print("Homework        :Not done yet. finish it quickly before going out!")

if weather =="rainy" and not (homework == "yes"):
    print("Best plan       :Stay in, finish your homework,then watch your favaroute show.")
elif weather == "sunny" and homework =="yes" and not (day in("Saturday","Sunday")):
    print("Best plan     :All set for a great school day. - you are prepared!")
elif day in ("Saturday","Sunday") and weather =="sunny":
    print("Best plan       :perfect weekend weather - Head outside and have fun!")
else:
    print("Best plan        :tske it one step at a time - you have got this!")

print()
print("Plan complete have a wonderful day")