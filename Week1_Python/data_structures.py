# Lists – ordered collection (like rows in Excel)
subjects = ["Computer science", "Math", "Electronics", "Data Science"]
print(f" First Subject: {subjects[0]}")     # Index starts at 0
print(f" last Subject: {subjects[-1]}")     # Negative = from end

# now add items to this list

subjects.append("python")  # append adds item(takes only onr argument) at the end of the list
subjects.insert(5, "advanced Excel")  # insert item at the desired index position
print("updated list : ", subjects)   
subjects[1:3] = ["power BI" , 9]  # replaced the values of 2nd and 3rd position with the new values like "power bi" and 9
                                  # also we can store int and string within the same list
print("updated subjects are : ", subjects)  
subjects[2:3]=["Math","Electronics"]   # to change a single value with multiple values
# subjects[2]="Math" # to change single item with single values
print("Re_updated subjects are : ", subjects)
subjects[3] , subjects[4] = subjects[4] , subjects[3]  # Swap the value at index 3 (which is "electronics") with the value at index 4 (which is data science) . by this we can reposition the subjects order by stepping 2 for list slicing in the below code
print(f"graduation subs are : {subjects[0:5:2]}")
subjects.append("python")  # list allows duplicates

profile = {
    "name": "Subhadeep",
    "age": 30,
    "city": "Kolkata",
    "goal": "Data Scientist by Sep 2026",
    "daily_hours": 4
}
profile["backup_role"] = "Data Analyst"
print("my profile ::-->> \n" ,profile)
# print(f"my city is : {list(profile.values())[2]}") # this creates a separate list of the dict values and returns the value of index 2 which is "kolkata" 
print("City:", profile["city"])

skill_to_learn = ["pandas", "probability & Statistics"]
skill_to_learn.insert(0, "machine learning")
print("skills to learn", skill_to_learn)
print("top skill : ", skill_to_learn[0])

daily_plan = {"hours": 4, 
              "focus": "Python"}
daily_plan["project"]= "EDA"
print(daily_plan)