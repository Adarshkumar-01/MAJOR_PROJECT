import json

data_types_content ={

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

"quiz_questions": json.dumps([

    {
        "question": "Which data type stores decimal values?",
        "options": [
            "int",
            "char",
            "double",
            "boolean"
        ],
        "answer": "double"
    },

    {
        "question": "Which data type stores true/false values?",
        "options": [
            "int",
            "boolean",
            "char",
            "double"
        ],
        "answer": "boolean"
    }

]),
"example code":"""public class Main {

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