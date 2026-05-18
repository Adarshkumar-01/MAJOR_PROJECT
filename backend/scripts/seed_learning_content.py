import json

from database.db import SessionLocal

from models.concept import Concept

db = SessionLocal()


# =========================
# VARIABLES CONTENT
# =========================

variables_content = {

    "detailed_explanation":

    """
Variables are named memory locations used to store data in a program.

Think of a variable like a labeled container.
Each container stores a specific type of value.

For example:

- age stores numbers
- name stores text
- price stores decimal values

Variables make programs dynamic.
Instead of hardcoding values everywhere,
we store information in variables and reuse them.

In Java, every variable must have:

1. Data type
2. Variable name
3. Value (optional during declaration)

Example:

int age = 20;

Here:

- int → data type
- age → variable name
- 20 → value

Variables improve readability,
maintainability,
and flexibility of programs.
    """,

    "syntax_explanation":

    """
Java Variable Syntax:

dataType variableName = value;

Example:

int age = 25;

Breakdown:

- int → integer data type
- age → variable name
- = → assignment operator
- 25 → assigned value

Rules for variable names:

1. Cannot start with numbers
2. Cannot contain spaces
3. Cannot use Java keywords
4. Should use meaningful names

Good Example:

int studentMarks;

Bad Example:

int x;
    """,

    "theory_examples":

    """
Real World Analogy:

Imagine labeled boxes in a warehouse.

One box stores books.
Another stores clothes.
Another stores electronics.

Similarly:

Variables store different types of data.

Examples:

- String name = "John";
- int marks = 90;
- double salary = 45000.75;

Each variable stores specific information
for later use in the program.
    """,

    "key_points":

    """
1. Variables store data temporarily.
2. Every variable needs a data type.
3. Variable names should be meaningful.
4. Variables make programs reusable.
5. Variables can change during execution.
    """,

    "common_mistakes":

    """
1. Using variables without initialization.
2. Giving invalid variable names.
3. Using wrong data types.
4. Confusing assignment (=) with comparison (==).
5. Declaring duplicate variable names.
    """,

    "quiz_questions":

    json.dumps([

        {

            "question":

            "What is a variable?",

            "options": [

                "A loop",

                "A memory location",

                "A class",

                "A package"
            ],

            "answer":

            "A memory location"
        },

        {

            "question":

            "Which is a valid variable declaration?",

            "options": [

                "int 1age = 10",

                "int age = 10",

                "int class = 5",

                "int student age = 20"
            ],

            "answer":

            "int age = 10"
        }
    ])
}

# =========================
# DATA TYPES
# =========================
{
    "language": "Java",

    "topic": "Data Types",

    "difficulty": "Beginner",

    "order_index": 2,

    "explanation":

    """
    Data types in Java define the type of
    value a variable can store.
    They help Java allocate memory properly
    and perform correct operations.
    """,

    "detailed_explanation":

    """
    In Java, every variable must have a data type.
    A data type tells the compiler what kind of
    data will be stored inside a variable.

    Java has two major categories of data types:

    1. Primitive Data Types
    2. Non-Primitive Data Types

    Primitive data types are predefined by Java
    and store simple values directly in memory.

    Common primitive data types include:

    - int → stores integers
    - double → stores decimal values
    - char → stores single characters
    - boolean → stores true or false values

    Choosing the correct data type improves
    memory efficiency and program accuracy.

    Example:
    int age = 18;

    Here:
    - int is the data type
    - age is the variable name
    - 18 is the stored value

    Data types are one of the most important
    foundations of Java programming because
    every program relies on storing and
    manipulating data correctly.
    """,

    "syntax_explanation":

    """
    General Syntax:

    dataType variableName = value;

    Examples:

    int age = 18;

    double salary = 45000.75;

    char grade = 'A';

    boolean isPassed = true;
    """,

    "theory_examples":

    """
    Example 1:
    int marks = 95;

    Example 2:
    double temperature = 36.5;

    Example 3:
    char section = 'B';

    Example 4:
    boolean isJavaFun = true;
    """,

    "key_points":

    """
    - Every variable must have a data type
    - Data types define memory allocation
    - Primitive types store simple values
    - Correct data types improve performance
    - Java is strongly typed
    """,

    "common_mistakes":

    """
    - Storing decimal values inside int
    - Using wrong quotation marks for char
    - Forgetting variable initialization
    - Confusing char and String
    - Using incompatible assignments
    """,

    "quiz_questions":

    """
    1. Which data type stores decimal values?

    2. Which data type stores true/false?

    3. Is Java strongly typed?

    4. What is the difference between int and double?

    5. Which data type stores a single character?
    """,

    "example_code":

    """
public class Main {

    public static void main(String[] args) {

        int age = 18;

        double salary = 50000.50;

        char grade = 'A';

        boolean isPassed = true;

        System.out.println(age);

        System.out.println(salary);

        System.out.println(grade);

        System.out.println(isPassed);
    }
}
    """
}
# =========================
# LOOPS CONTENT
# =========================

loops_content = {

    "detailed_explanation":

    """
Loops are used to execute a block of code repeatedly.

Instead of writing the same code many times,
loops automate repetition.

Loops are extremely important in programming because
many real-world tasks require repeated execution.

Examples:

- Printing numbers
- Traversing arrays
- Processing records
- Repeating calculations

Java provides several loop types:

1. for loop
2. while loop
3. do-while loop

Each loop is useful in different situations.

Loops reduce code duplication
and make programs efficient.
    """,

    "syntax_explanation":

    """
For Loop Syntax:

for(initialization; condition; update) {

    // code
}

Example:

for(int i = 0; i < 5; i++) {

    System.out.println(i);
}

Breakdown:

- initialization → starting point
- condition → loop continuation condition
- update → value change after each iteration

While Loop Syntax:

while(condition) {

    // code
}
    """,

    "theory_examples":

    """
Real World Analogy:

Imagine a teacher calling attendance.

The teacher repeatedly calls names
until all students are checked.

Similarly,
loops repeatedly execute instructions
until a condition becomes false.

Examples:

- Printing numbers from 1 to 10
- Reading array elements
- Calculating sum of values
    """,

    "key_points":

    """
1. Loops automate repetition.
2. for loop is useful when iterations are known.
3. while loop is useful when iterations are unknown.
4. Infinite loops should be avoided.
5. Loop conditions must eventually become false.
    """,

    "common_mistakes":

    """
1. Infinite loops.
2. Incorrect loop conditions.
3. Forgetting increment/decrement.
4. Off-by-one errors.
5. Modifying loop variables incorrectly.
    """,

    "quiz_questions":

    json.dumps([

        {

            "question":

            "Which loop is best when iterations are known?",

            "options": [

                "for loop",

                "while loop",

                "do-while loop",

                "switch"
            ],

            "answer":

            "for loop"
        },

        {

            "question":

            "What causes an infinite loop?",

            "options": [

                "Condition never becomes false",

                "Using arrays",

                "Using variables",

                "Using methods"
            ],

            "answer":

            "Condition never becomes false"
        }
    ])
}


# =========================
# UPDATE VARIABLES
# =========================

variables = db.query(Concept).filter(

    Concept.topic.ilike("%variable%")
).first()

if variables:

    for key, value in variables_content.items():

        setattr(variables, key, value)

    print("Variables content updated")


# =========================
# UPDATE LOOPS
# =========================

loops = db.query(Concept).filter(

    Concept.topic.ilike("%loop%")
).first()

if loops:

    for key, value in loops_content.items():

        setattr(loops, key, value)

    print("Loops content updated")


# =========================
# COMMIT
# =========================

db.commit()

db.close()

print("Learning content seeding completed")