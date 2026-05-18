import requests
import random

from models import concept

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:6.7b"


def generate_adaptive_problem(

    concept,

    difficulty,
):
    """
    Generate adaptive coding problems
    based on mastery level.
    """

    # Adaptive Difficulty Logic

    difficulty = difficulty.capitalize()
    if difficulty == "Completed":

        return {

        "completed": True,

        "message":

        "🎉 Concept completed successfully."
    }
    # =========================
# VARIABLES
# =========================

    if concept.lower() == "variables":

        if difficulty == "Easy":

            easy_problems = [

            {

            "title":
            "Store Student Age",

            "description":

            """
            Write a Java program to store
            a student's age in a variable
            and print it.
            """,

            "expected_output":

            """
Age: 18
            """
            },

            {

            "title":
            "Add Two Numbers",

            "description":

            """
            Write a Java program to store
            two numbers in variables
            and print their sum.
            """,

            "expected_output":

            """
Sum: 30
            """
            },

            {

            "title":
            "Store Student Marks",

            "description":

            """
            Write a Java program to store
            student marks in a variable
            and print them.
            """,

            "expected_output":

            """
Marks: 95
            """
            }
        ]

        selected_problem = random.choice(
        easy_problems
    )

        return {

        "title":
        selected_problem["title"],

        "difficulty":
        difficulty,

        "description":
        selected_problem["description"],

        "starter_code":

        """
public class Main {

    public static void main(String[] args) {

        // Write your code here

    }
}
        """,

        "expected_output":
        selected_problem["expected_output"],

        "constraints": [

            "Use variables properly",

            "Print formatted output"
        ]
    }

    elif difficulty == "Medium":

        medium_problems = [

        {

            "title":
            "Temperature Converter",

            "description":

            """
            Write a Java program to convert
            Celsius to Fahrenheit using variables.
            """,

            "expected_output":

            """
Fahrenheit: 98.6
            """
        },

        {

            "title":
            "Simple Interest Calculator",

            "description":

            """
            Write a Java program to calculate
            simple interest using variables.
            """,

            "expected_output":

            """
Simple Interest: 200
            """
        },

        {

            "title":
            "Area of Rectangle",

            "description":

            """
            Write a Java program to calculate
            area of rectangle using variables.
            """,

            "expected_output":

            """
Area: 50
            """
        }
    ]

        selected_problem = random.choice(
        medium_problems
    )

        return {

        "title":
        selected_problem["title"],

        "difficulty":
        difficulty,

        "description":
        selected_problem["description"],

        "starter_code":

        """
public class Main {

    public static void main(String[] args) {

        // Write your code here

    }
}
        """,

        "expected_output":
        selected_problem["expected_output"],

        "constraints": [

            "Use variables properly",

            "Use meaningful calculations"
        ]
    }
    else:

        hard_problems = [

        {

            "title":
            "Salary Breakdown",

            "description":

            """
            Write a Java program to calculate
            gross salary using basic pay,
            bonus, and deductions.
            """,

            "expected_output":

            """
Gross Salary: 55000
            """
        },

        {

            "title":
            "Compound Expression Calculator",

            "description":

            """
            Write a Java program to evaluate
            a complex mathematical expression
            using variables.
            """,

            "expected_output":

            """
Result: 145
            """
        },

        {

            "title":
            "Student Result Analyzer",

            "description":

            """
            Write a Java program to calculate
            total marks, average, and percentage
            using multiple variables.
            """,

            "expected_output":

            """
Average: 82
Percentage: 82%
            """
        }
    ]

    selected_problem = random.choice(
        hard_problems
    )

    return {

        "title":
        selected_problem["title"],

        "difficulty":
        difficulty,

        "description":
        selected_problem["description"],

        "starter_code":

        """
public class Main {

    public static void main(String[] args) {

        // Write your code here

    }
}
        """,

        "expected_output":
        selected_problem["expected_output"],

        "constraints": [

            "Use multiple variables",

            "Write optimized calculations",

            "Display formatted output"
        ]
    }
    # =========================
    # ARRAYS
    # =========================

    if concept.lower() == "arrays":

        if difficulty == "Easy":

            return {

                "title": "Find Maximum Element",

                "difficulty": difficulty,

                "description":

                """
                Given an integer array,
                find the maximum element.

                Return the maximum value.
                """,

                "starter_code":

                """
public class Main {

    public static int findMax(int[] arr) {

        // Write your logic here

        return 0;
    }

    public static void main(String[] args) {

        int[] arr = {2, 7, 1, 9, 5};

        System.out.println(findMax(arr));
    }
}
                """,

                "expected_output":

                """
9
                """,

                "constraints": [

                    "Array length >= 1",

                    "Time complexity target: O(n)"
                ]
            }

        elif difficulty == "Medium":

            return {

                "title": "Two Sum",

                "difficulty": difficulty,

                "description":

                """
                Given an integer array and a target,
                return indices of two numbers
                whose sum equals target.
                """,

                "starter_code":

                """
public class Main {

    public static int[] twoSum(
        int[] nums,
        int target
    ) {

        // Write your logic here

        return new int[]{};
    }

    public static void main(String[] args) {

        int[] nums = {2,7,11,15};

        int target = 9;

        int[] result =
            twoSum(nums, target);

        System.out.println(
            result[0] + " " + result[1]
        );
    }
}
                """,

                "expected_output":

                """
0 1
                """,

                "constraints": [

                    "Exactly one valid solution",

                    "Time complexity target: O(n)"
                ]
            }

        else:

            return {

                "title": "Maximum Subarray Sum",

                "difficulty": difficulty,

                "description":

                """
                Find the contiguous subarray
                with the largest sum.
                """,

                "starter_code":

                """
public class Main {

    public static int maxSubArray(
        int[] nums
    ) {

        // Write your logic here

        return 0;
    }

    public static void main(String[] args) {

        int[] nums =
            {-2,1,-3,4,-1,2,1,-5,4};

        System.out.println(
            maxSubArray(nums)
        );
    }
}
                """,

                "expected_output":

                """
6
                """,

                "constraints": [

                    "Use O(n) solution",

                    "Kadane's Algorithm recommended"
                ]
            }

    # =========================
    # DEFAULT FALLBACK
    # =========================

    return {

        "title": "Practice Problem",

        "difficulty": difficulty,

        "description":

        f"""
        Solve a coding challenge
        related to {concept}.
        """,

        "starter_code":

        """
public class Main {

    public static void main(String[] args) {

        // Write your code here
    }
}
        """,

        "expected_output":

        """
Output
        """,

        "constraints": [

            "Write clean code"
        ]
    }