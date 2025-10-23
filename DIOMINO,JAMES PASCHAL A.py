
print("==============================")
print("PYTHON INTERACTIVE TUTORIAL")
print("==============================")

def show_menu():
    print("\n📗 PRELIM LESSON")
    print("[1] ➦ Introduction")
    print("[2] ➦ What Is Programming")
    print("[3] ➦ Python Print Syntax")
    print("[4] ➦ Python Comments")
    print("[5] ➦ Variables and Data Types")
    print("[6] ➦  Arithmetic Operators")

    print("\n📘 MIDTERM LESSON")
    print("[7] ➦ Input Function")
    print("[8] ➦ f-string")
    print("[9] ➦ Conditional Statement")

    print("\n 📕 FINAL LESSONS")
    print("[10] ➦ Looping")

    print("\n 0.Exit")
    print("==============================================")

num = 1

while num != 0:
    show_menu()
    num = int(input("Enter your choice (1-10):"))

    if num == 0:
        print("niga???")
        break

    if num == 1:
        print("""
                INTRODUCTION

                 Python is a high-level, interpreted programming language known for its simplicity and readability. 
                 Created by Guido van Rossum and first released in 1991, 
                 Python emphasizes clean syntax and code readability, 
                 making it an excellent choice for beginners and professionals alike.

                Example:
                print('Hello, Python!) -> Output: Hello, Python!
                """)

    if num == 2:
        print("""

               WHAT IS PROGRAMMING

                 Programming is the process of writing instructions that a computer can understand and execute. 
                These instructions, called code, tell the computer what tasks to perform and how to perform them. 
                Programmers use programming languages (like Python, JavaScript, C++, etc.) to write this code.
                In simpler terms: programming is how humans communicate with computers to create software, 
                apps, websites, games, and many other things. """)

    if num == 3:
        print("""

                PYTHON PRINT SYNTAX

               *objects: One or more items to print.

                    sep: (Optional) Separator between items (default is space).
                    end: (Optional) What to print at the end (default is newline).
                    file: (Optional) Where to send the output (default is screen).
                    flush: (Optional) Whether to forcibly flush the output (default is False).

                    EXAMPLE  
                    print("Hello, world!")         
                     """)
    if num == 4:
        print("""
                PYTHON COMMENTS

                Python comments are notes in the code that the interpreter ignores. 
                They are used to explain code and make it more readable.
                """)

    if num == 5:
        print("""
                VARIABLES AND DATA TYPES

                A variable is a name used to store data.
                    You don’t need to declare the type — Python figures it out.
                    Data Type	Example	Description

                int	10	Integer (whole number)
                float	3.14	Decimal number
                str	"Hello"	String (text)
                bool	True, False	Boolean (True or False)
                list	[1, 2, 3]	Ordered collection (mutable)
                tuple	(1, 2, 3)	Ordered collection (immutable)
                dict	{"a": 1}	Key-value pairs (dictionary)
                set	{1, 2, 3}	Unordered, unique items
                """)

    if num == 6:
        print("""
                ARITHMETIC OPERATORS

        Arithmetic operators are used to perform basic mathematical operations. 
        These are common across most programming languages (like Python, Java, C++, etc.) 
        and also apply in basic math.

        Operator	Symbol	Description	Example	Result
        Addition	+	Adds two values	                    5 + 3 ➦ 8
        Subtraction	-	Subtracts right from left	        5 - 3 ➦ 2
        Multiplication	*	Multiplies two values	        5 * 3 ➦ 15
        Division	/	Divides left by right	            6 / 3 ➦ 2.0
        Modulus	%	Remainder of division	                5 % 3 ➦ 2
        Exponentiation	*	Raises power (Python syntax)    2 * 3 ➦ 8

                 """)

    if num == 7:
        print("""
                INPUT FUNCTION

                The input function is used to take input from the user while a program is running. 
                It lets the user type something, and the program can then use that data.

                EXAMPLE
                The program waits for the user to type something.
                Whatever the user types is stored as a string in the variable name.
                Then the program prints a greeting using the input.
                """)

    if num == 8:
        print("""
                F-STRING

                Introduced in Python 3.6.
                 A way to embed expressions inside string literals, using {} braces.
                They make string formatting simpler and more readable.  

                EXAMPLE
                name = "Alice"
                age = 30
                message = f"My name is {name} and I am {age} years old."
                print(message)     
                """)

    if num == 9:
        print("""
                CONDITIONAL STATEMENTS

                Conditional statements let your program make 
                decisions based on conditions — basically, “if this happens, do that.”

                if
                else if or elif (short for "else if")
                else 

                EXAMPLE
                age = 18

                if age >= 18:
                    print("You are an adult.")
                else:
                    print("You are a minor.")

                 OTHERS 

                > - Greater than 
                < - Less than
                == - Equal to
                != Not equal to 
                >= - Greater than or equal to
                <= - Less than or equal to

                """)

    if num == 10:
        print("""
                
               LOOPING 
                
        A for loop is used for iterating over a sequence (that is either a list, a tuple, a dictionary, a set, or a string).
        This is less like the for keyword in other programming languages, and works more like an iterator method as found in other object-orientated programming languages.
        With the for loop we can execute a set of statements, once for each item in a list, tuple, set etc.

        EXAMPLE
        fruits = ["apple", "banana", "cherry"]
        for x in fruits:
        print(x)

        WHILE LOOPS
        With the while loop we can execute a set of statements as long as a condition is true.

        EXAMPLE
        i = 1
        while i < 6:
        print(i)
        i += 1
        """)

    else:
        print("Invalid! Please enter a number between 0 and 10")

    input("\nPress enter to return to the menu")