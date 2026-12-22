# This is Helper file which has reusable functions for input validation 
def get_int(prompt,low,high):
        while True:
            try:
                value=int(input(prompt))
                if value >high or value <low:
                    print(f"Please enter between {low} and {high}")
                else:
                    return value
            except ValueError:
                print("Please enter Whole number")

def get_float(prmopt,low,high):
    while True:
        try:
            number=float(input(prmopt))
            if number >=low and number <= high:
                return number
            else:
                f"Please enter between {low} and {high}"
        except:
            print("Please Enter a number")

def get_text(prompt,min_len,max_len):
    while True:
            text=input(prompt).strip()
            if len(text) < min_len or len(text) >max_len:
                print("please enter text like YYYY-MM-DD ")
            else:
                return text
def get_date(prompt):
     while True:
          date=input(prompt).strip()
          if len(date)==10:
               if date[4]=="-" and date [7]== "-":
                    return date
