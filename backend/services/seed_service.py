from sqlalchemy.orm import Session
from ..models.concept import Concept


def seed_concepts(db: Session):
    """
    Seed the database with initial programming concepts.
    Only inserts concepts if they don't already exist.
    
    Args:
        db: Database session
    """
    concepts = [
        {
            "topic": "Variables",
            "difficulty": "Easy",
            "order_index": 1,
            "explanation": """
Variables store data that a program can use.
In Java, every variable has a type and a name.
You must declare a variable before using it.
Values can be changed during program execution.
Clear names make code easier to read and maintain.
            """.strip(),
            "example_code": """
public class VariablesExample {
    public static void main(String[] args) {
        int age = 25;
        String name = "John";
        System.out.println(name + " is " + age + " years old.");
        age = 26;
        System.out.println("Next year: " + age);
    }
}
            """.strip(),
        },
        {
            "topic": "Data Types",
            "difficulty": "Easy",
            "order_index": 2,
            "explanation": """
Data types define what kind of value a variable holds.
Primitive types include int, double, boolean, and char.
Reference types include String and arrays.
Choosing the right type helps avoid errors.
Type declarations allow the compiler to check your code.
            """.strip(),
            "example_code": """
public class DataTypesExample {
    public static void main(String[] args) {
        int count = 10;
        double price = 19.99;
        boolean inStock = true;
        char grade = 'A';
        String item = "Book";
        System.out.println(item + " " + grade + " " + price + " " + inStock + " " + count);
    }
}
            """.strip(),
        },
        {
            "topic": "Operators",
            "difficulty": "Easy",
            "order_index": 3,
            "explanation": """
Operators perform actions on values and variables.
Arithmetic operators include +, -, *, /, and %.
Comparison operators return true or false.
Logical operators combine boolean expressions.
Operators are key to calculations and conditions.
            """.strip(),
            "example_code": """
public class OperatorsExample {
    public static void main(String[] args) {
        int a = 8;
        int b = 3;
        System.out.println("Sum: " + (a + b));
        System.out.println("Product: " + (a * b));
        System.out.println("Is a > b? " + (a > b));
        System.out.println("Both positive? " + (a > 0 && b > 0));
    }
}
            """.strip(),
        },
        {
            "topic": "Conditionals",
            "difficulty": "Easy",
            "order_index": 4,
            "explanation": """
Conditionals control which code runs based on a test.
The if statement runs a block when a condition is true.
The else block runs when the condition is false.
You can chain checks with else if.
This enables decision making in programs.
            """.strip(),
            "example_code": """
public class ConditionalsExample {
    public static void main(String[] args) {
        int score = 78;
        if (score >= 90) {
            System.out.println("Grade A");
        } else if (score >= 75) {
            System.out.println("Grade B");
        } else {
            System.out.println("Grade C");
        }
    }
}
            """.strip(),
        },
        {
            "topic": "Loops",
            "difficulty": "Easy",
            "order_index": 5,
            "explanation": """
Loops repeat code while a condition is true.
The for loop is used when the number of iterations is known.
The while loop is used when the end condition is not fixed.
Loops reduce repetition and keep code concise.
Careful conditions prevent infinite loops.
            """.strip(),
            "example_code": """
public class LoopsExample {
    public static void main(String[] args) {
        for (int i = 1; i <= 3; i++) {
            System.out.println("Count: " + i);
        }
        int n = 3;
        while (n > 0) {
            System.out.println("While: " + n);
            n--;
        }
    }
}
            """.strip(),
        },
        {
            "topic": "Methods",
            "difficulty": "Medium",
            "order_index": 6,
            "explanation": """
Methods group reusable logic into named blocks.
They can accept parameters and return values.
Using methods makes code modular and easier to test.
The main method is the program entry point.
Good method names describe the action performed.
            """.strip(),
            "example_code": """
public class MethodsExample {
    public static void main(String[] args) {
        int result = add(4, 6);
        System.out.println("Sum: " + result);
    }

    static int add(int a, int b) {
        return a + b;
    }
}
            """.strip(),
        },
        {
            "topic": "Arrays",
            "difficulty": "Medium",
            "order_index": 7,
            "explanation": """
Arrays store multiple values of the same type.
They have a fixed size defined at creation.
Array elements are accessed by index starting at 0.
Loops are commonly used to process arrays.
Arrays simplify working with lists of data.
            """.strip(),
            "example_code": """
public class ArraysExample {
    public static void main(String[] args) {
        int[] scores = {85, 90, 78};
        int total = 0;
        for (int score : scores) {
            total += score;
        }
        System.out.println("Average: " + (total / scores.length));
    }
}
            """.strip(),
        },
        {
            "topic": "Classes and Objects",
            "difficulty": "Medium",
            "order_index": 8,
            "explanation": """
Classes define blueprints for creating objects.
Objects are instances of a class with their own data.
Fields store object state, and methods define behavior.
Using classes organizes code around real-world concepts.
This is a core idea of object-oriented programming.
            """.strip(),
            "example_code": """
public class ClassesExample {
    public static void main(String[] args) {
        Student s = new Student("Ava");
        s.printName();
    }
}

class Student {
    private String name;

    Student(String name) {
        this.name = name;
    }

    void printName() {
        System.out.println("Student: " + name);
    }
}
            """.strip(),
        },
        {
            "topic": "Inheritance",
            "difficulty": "Medium",
            "order_index": 9,
            "explanation": """
Inheritance lets one class reuse another class's features.
A subclass extends a superclass to add or override behavior.
This reduces duplication and supports code reuse.
The super keyword accesses the parent class.
Inheritance helps model is-a relationships.
            """.strip(),
            "example_code": """
public class InheritanceExample {
    public static void main(String[] args) {
        Dog dog = new Dog();
        dog.speak();
    }
}

class Animal {
    void speak() {
        System.out.println("Animal sound");
    }
}

class Dog extends Animal {
    @Override
    void speak() {
        System.out.println("Woof");
    }
}
            """.strip(),
        },
        {
            "topic": "Exception Handling",
            "difficulty": "Medium",
            "order_index": 10,
            "explanation": """
Exceptions handle unexpected errors during runtime.
The try block contains code that may fail.
The catch block handles the error safely.
The finally block runs cleanup code when needed.
Handling exceptions improves program stability.
            """.strip(),
            "example_code": """
public class ExceptionExample {
    public static void main(String[] args) {
        try {
            int result = 10 / 0;
            System.out.println(result);
        } catch (ArithmeticException e) {
            System.out.println("Cannot divide by zero");
        }
    }
}
            """.strip(),
        },
    ]

    inserted = 0
    for concept in concepts:
        existing = db.query(Concept).filter(
            Concept.language == "Java",
            Concept.topic == concept["topic"]
        ).first()
        if existing:
            continue

        db.add(Concept(
            language="Java",
            topic=concept["topic"],
            difficulty=concept["difficulty"],
            order_index=concept["order_index"],
            explanation=concept["explanation"],
            example_code=concept["example_code"],
        ))
        inserted += 1

    if inserted:
        db.commit()
        print(f"Seeded {inserted} concept(s).")
    else:
        print("No concepts inserted. All concepts already exist.")
