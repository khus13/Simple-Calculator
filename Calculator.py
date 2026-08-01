#GUI Calculator made with Python and Tkinter
import tkinter as tk

#Global Variable to Store Calculation
calculation = ""

#Functions to Handle Button Clicks and Calculation
def add_to_calculation(symbol):
    global calculation
    calculation += str(symbol)
    text_result.delete("1.0", "end")
    text_result.insert("1.0", calculation)

#Function to Evaluate the Calculation and Display the Result
def evaluate_calculation():
    global calculation
    try:
        result = str(eval(calculation, {"__builtins__": {}}, {})) #This restricts the eval function to only evaluate mathematical expressions and prevents access to built-in functions for security reasons.
        calculation = result #The result is stored back in the calculation variable so that the user can continue to perform calculations with the result.
        text_result.delete("1.0", "end") #The display field is cleared before displaying the result to ensure that only the result is shown.
        text_result.insert("1.0", calculation)
    except Exception:
        clear_calculation()
        text_result.insert("1.0", "Error")

#Function to Clear the Calculation and Display Field
def clear_calculation():
    global calculation
    calculation = ""
    text_result.delete("1.0", "end")

#Main Window (Size, Title)
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

#Display Field (Inputs Displayed Here)
text_result = tk.Text(root, height=3, width=15, font=("Inter", 26))
text_result.grid(columnspan=5)

#Buttons (Numbers and Operations)
btn_1 = tk.Button(root, text="1", command=lambda: add_to_calculation(1), width=5, font=("Inter", 14))
btn_1.grid(row=2, column=1)
btn_2 = tk.Button(root, text="2", command=lambda: add_to_calculation(2), width=5, font=("Inter", 14))
btn_2.grid(row=2, column=2)
btn_3 = tk.Button(root, text="3", command=lambda: add_to_calculation(3), width=5, font=("Inter", 14))
btn_3.grid(row=2, column=3)
btn_4 = tk.Button(root, text="4", command=lambda: add_to_calculation(4), width=5, font=("Inter", 14))
btn_4.grid(row=3, column=1)
btn_5 = tk.Button(root, text="5", command=lambda: add_to_calculation(5), width=5, font=("Inter", 14))
btn_5.grid(row=3, column=2)
btn_6 = tk.Button(root, text="6", command=lambda: add_to_calculation(6), width=5, font=("Inter", 14))
btn_6.grid(row=3, column=3)
btn_7 = tk.Button(root, text="7", command=lambda: add_to_calculation(7), width=5, font=("Inter", 14))
btn_7.grid(row=4, column=1)
btn_8 = tk.Button(root, text="8", command=lambda: add_to_calculation(8), width=5, font=("Inter", 14))
btn_8.grid(row=4, column=2)
btn_9 = tk.Button(root, text="9", command=lambda: add_to_calculation(9), width=5, font=("Inter", 14))
btn_9.grid(row=4, column=3)
btn_0 = tk.Button(root, text="0", command=lambda: add_to_calculation(0), width=5, font=("Inter", 14))
btn_0.grid(row=5, column=2)

btn_add = tk.Button(root, text="+", command=lambda: add_to_calculation("+"), width=5, font=("Inter", 14))
btn_add.grid(row=2, column=4)
btn_sub = tk.Button(root, text="-", command=lambda: add_to_calculation("-"), width=5, font=("Inter", 14))
btn_sub.grid(row=3, column=4)
btn_mul = tk.Button(root, text="*", command=lambda: add_to_calculation("*"), width=5, font=("Inter", 14))
btn_mul.grid(row=4, column=4)
btn_div = tk.Button(root, text="/", command=lambda: add_to_calculation("/"), width=5, font=("Inter", 14))
btn_div.grid(row=5, column=4)
btn_eq = tk.Button(root, text="=", command=evaluate_calculation, width=5, font=("Inter", 14))
btn_eq.grid(row=5, column=1)
btn_clear = tk.Button(root, text="C", command=clear_calculation, width=5, font=("Inter", 14))
btn_clear.grid(row=5, column=3)

root.mainloop() #mainloop() is a method that keeps the window open and listens for events, such as button clicks, until the user closes the window.

"""Note: 
The eval() function is used to evaluate the mathematical expression entered by the user. 
However, it can be dangerous if used with untrusted input, 
as it can execute arbitrary code. In this implementation, 
we restrict the eval() function to only evaluate mathematical expressions and prevent access 
to built-in functions for security reasons."""