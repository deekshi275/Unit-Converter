def km_to_miles(km):
    return km * 0.621371

def mils_to_km(miles):
    return miles / 0.621371

def c_to_f(celsius):
    return(celsius*9/5)+32

def f_to_c(fahrenheit):
    return(fahrenheit-32)*5/9

# Additional conversion functions
def kg_to_lb(kg):
    return kg * 2.20462

def lb_to_kg(lb):
    return lb / 2.20462

def m_to_ft(m):
    return m * 3.28084

def ft_to_m(ft):
    return ft / 3.28084

def l_to_gal(l):
    return l * 0.264172

def gal_to_l(gal):
    return gal / 0.264172

print("unit_converter")
print("1. Kilometers to Miles")
print("2. Miles to Kilometers")
print("3. Celsius to Fahrenheit")
print("4. Fahrenheit to Celsius")
print("5. Kilograms to Pounds")
print("6. Pounds to Kilograms")
print("7. Meters to Feet")
print("8. Feet to Meters")
print("9. Liters to Gallons")
print("10. Gallons to Liters")

choice = int(input("Choose a conversion (1-10): "))
try:
    if choice == 1:
        x = km_to_miles(float(input("Enter kilometers: ")))
        print(f"Answer is {x}")
    elif choice == 2:
        y = mils_to_km(float(input("Enter miles: ")))
        print(f"Answer is {y}")
    elif choice == 3:
        xy = c_to_f(float(input("Enter Celsius: ")))
        print("Answer is", xy)
    elif choice == 4:
        yx = f_to_c(float(input("Enter Fahrenheit: ")))
        print("Answer is", yx)
    elif choice == 5:
        kg = kg_to_lb(float(input("Enter kilograms: ")))
        print("Answer is", kg)
    elif choice == 6:
        lb = lb_to_kg(float(input("Enter pounds: ")))
        print("Answer is", lb)
    elif choice == 7:
        m = m_to_ft(float(input("Enter meters: ")))
        print("Answer is", m)
    elif choice == 8:
        ft = ft_to_m(float(input("Enter feet: ")))
        print("Answer is", ft)
    elif choice == 9:
        l = l_to_gal(float(input("Enter liters: ")))
        print("Answer is", l)
    elif choice == 10:
        gal = gal_to_l(float(input("Enter gallons: ")))
        print("Answer is", gal)
    else:
        print("Invalid choice")
except ValueError:
    print("Please enter a valid number")