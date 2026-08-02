import json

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
