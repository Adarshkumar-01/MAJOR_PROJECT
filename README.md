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

INSTALL OLLLMA
- MODEL IS  "deepseek-coder:6.7b"

BEFORE START CONFIGURE .env
- rename from ".env.example" to ".env" only
- inside put all the details whatever is there (without using "" )

TO SETUP DATABSE
- mysql -u root -p
- CREATE DATABASE adaptive_tutor;
mysql -u root -p adaptive_tutor < database/database.sql

TO START THE BACKEND
- first set the path in cmd to MAJOR PROJECT\backend
- to do this open vsCODE IN MAJOR PROJECT folder IN TERMINAL  it will show something like " ....\MAJOR PROJECT>"
- that type in cmd
- (cd backend)
- type on cmd
- ( uvicorn main:app --reload)

TO START FRONT END 
- first split the terminal and set path MAJOR PROJECT\frontend
- to start type npm run dev 





