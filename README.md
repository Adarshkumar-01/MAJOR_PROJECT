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

TO TEST BACKEND 
- use 
{
  "concept_id": 2,
  "code": "public class Main {\npublic static void main(String[] args) {\nSystem.out.println(\"Test\");\n}\n}"
}