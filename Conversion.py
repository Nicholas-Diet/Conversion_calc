#Creates the nested dictionary convertions options with a dict inside with convertions
#Changing the categories to all lowercase while keeping units correct 
#makes .lower() check easier in input for just category needed find_key() for units 
categories = {'pressure' : {'Pa' : 1,
                            'kPa' : 1000,
                            'MPa' : 1_000_000,
                            'psi': 6_894.76,
                            'ksi' : 6_894_760},

                'force' : {'N' : 1,
                           'kN' : 1000},

                'length' : {'mm' : 0.001,
                            'cm' : 0.01,
                            'm' : 1,
                            'km' : 1000},

                'temp'  : {'Celsius' : 1,
                           'Fahrenheit' : 1}
              }

#function to convert given a value and what unit to convert 
def convert(value, from_unit, to_unit, table):
    '''Converts Value Given from our list'''
    result = value * table[from_unit] / table[to_unit]
    return result
#allows for entering mpa and kpa while still returning KPa and MPa
def find_key(user_input, table):
    '''Returns the correct capitalization of key in answer'''
    for key in table:
        if key.lower() == user_input.lower():
            return key
    return None

def temp_convert(value, from_unit, to_unit):
    '''Converts temp'''
    if from_unit == to_unit:
        return value
    elif from_unit == 'Celcius':
        result = (value * 9 / 5) + 32
        return result
    elif from_unit == 'Fahrenheit':
        result = (value - 32) * 5 / 9  
        return result

def ask_unit(prompt, table):
    while True:
        unit = find_key(input(prompt), table)
        if unit is not None:
            return unit
        print("Please enter a proper unit")

def ask_value():
    while True:
        try:
            return float(input("What is your value: "))
        except ValueError:
            print("Please enter a numerical value")

print("This is a conversion calculator")
print("---------------------------------------------")
print("Conversion options: Length, Force, Pressure, Temp")

#starts the history list needs to be before loop 
conversion_history = []

#main while loop to run until closed
while True:
    #trys this if error arrises from inputs goes to except block main errors keyvalue and value
    try:
        category = input("Enter what unit conversion you would like (Type 'q' to quit): ").lower()
        if category == 'q':
            break
        #THIS GOES INTO THE MPA AND KPA OR LENGTH ETC 
        table = categories[category]

        value = ask_value()
        print(f"Your options are {list(table.keys())}") 
        from_unit = ask_unit("From what unit: ", table)
        to_unit = ask_unit("To what unit: ", table)

        if category == 'temp':
            result = temp_convert(value, from_unit, to_unit)
            entry = (f"{value} Degrees {from_unit} is {result:.4g} Degrees {to_unit}")
        else: 
            result = convert(value, from_unit, to_unit, table)
            entry = (f"{value} {from_unit} is {result:.4g} {to_unit}")

        print(entry)
        conversion_history.append(entry)
  
    except KeyError: 
        print("Please enter a valid category or check for typos")

#First checks if any entries 
if not conversion_history:
    print("No Entries Detected")
#Goes to save view or not do anything with history if any 
else:
    print("Conversions finished")
    print("-----------------------------------------------------")
    answer = input("Save History (s), View History (v), neither (n): ").lower()
    if answer == 's':
        #with closes the file after writing
        with open("notes.txt" , "w") as f:
            for entry in conversion_history:
                f.write(f"{entry}\n")
        print("Saved to notes!")
    elif answer == 'v':
        for entry in conversion_history:
            print(entry)
print("Thanks for using my app!")            


