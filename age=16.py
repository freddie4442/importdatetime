from datetime import date

def  age_from_year(birth_year):
    today = date.today()
    age = today.year - birth_year
    return age

if __name__=="__main__":
    try:
        y = int(input("Enter your birth year (e.g. 2005): ").strip())
        if y <= 0:
            raise ValueError("Year must be positive.")
        print("You are about", age_from_year(y), "years old.")
    except ValueError as e:
        print("invalid input:", e)




       



