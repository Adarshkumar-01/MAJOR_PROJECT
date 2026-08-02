import json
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
