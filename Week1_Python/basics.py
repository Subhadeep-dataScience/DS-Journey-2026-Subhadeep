#1. variables -store data 
age = 30                  # Integer (whole number)
name = "Subhadeep"        # String (text) – use quotes
height = 5.8              # Float (decimal)
is_learning = True        # Boolean (True/False)
graduation_year = 2019
years_since_grad = 2026 - graduation_year

print(f"hello, {name }! you are {age} years old")
print(f"your height is {height} ft, and learning DS?? {is_learning}")
print(f"Graduated in the year {graduation_year}, {years_since_grad} years ago - time for DS ")
# 2. Operations
next_age = age + 1 
# wrong_name = name + age #(TypeError: can only concatenate str (not "int") to str)if we use concatenate it will add int with int and string with string
greeting = name + " from Kolkata"
where_from = " from Kolkata"
print(f"Next year: {next_age}")
print(greeting)

# 3. Type checking (super useful for debugging data bugs)
print(type(age))       # <class 'int'>
print(type(name))      # <class 'str'>
print(type(height))    # <class 'float'>

# 4. imagine storing one row of data
person = {
    "name": name,
    "age": age,
    "city":where_from
}
value_by_index = list(person.values())[0] #Convert values to a list and get the value at index 0
print(f"you are {person.get("name")} :: and your full details in our database is {person} \n coded as ''dictionary''")
print(f"you are {value_by_index}")     

