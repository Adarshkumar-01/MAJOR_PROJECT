## adaptive tutor project
to run this project make sure u have py 3.10.10 installed
- first step
- create the venv command is
- (py -3.10 -m venv project)
- To start venv type in cmd
- (project\scripts\activate)

second step
- install all the requirement that is present in requirement.txt file
- command is
- (pip install requirement.txt)

TO START THE BACKEND
- first set the path in cmd to MAJOR PROJECT\backend
- to do this open vsCODE IN MAJOR PROJECT folder IN TERMINAL  it will show something like " ....\MAJOR PROJECT>"
- that type in cmd
- (cd backend)
- type on cmd
- ( uvicorn main:app --reload)
- AFTER BACKEND IS STARTED GO TO BELOW LINK
- http://127.0.0.1:8000/docs#

TO TEST BACKEND
- use
- {
  "concept_id": 2,
  "code": "public class Main {\npublic static void main(String[] args) {\nSystem.out.println(\"Test\");\n}\n}"
}

-standard loop 
- {
  "concept_id": 2,
  "code": "public class Main {\npublic static void main(String[] args) {\nfor (int i = 1; i <= 10; i++) {\nSystem.out.println(\"Iteration: \" + i);\n}\n}\n}"
}
- large loop 
- {
  "concept_id": 2,
  "code": "public class Main {\npublic static void main(String[] args) {\nfor (int i = 0; i < 1000000; i++) {\n// Simulating heavy workload\nif (i % 100000 == 0) System.out.println(\"Reached: \" + i);\n}\nSystem.out.println(\"Large loop completed.\");\n}\n}"
}
-infinite loop 
- {
  "concept_id": 2,
  "code": "public class Main {\npublic static void main(String[] args) {\nwhile (true) {\n// This will run forever until the thread is interrupted\n}\n}\n}"
}