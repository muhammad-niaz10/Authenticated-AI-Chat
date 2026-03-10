1- HOW THE CHATBOT WORKS

-- The user will send the prompt the prompt will validate first (empty input, max 300 words etc) then it will go through the fastapi to our gemini model then my api hit and i set the time of 60 seconds if the response take more than 60 seconds it will raise an httexception of 500 and if everything goes well it will gives the response





2- HOW LLM API IS INTEGRATED

-- FIRSTLY I GO TO THE GOOGLE AI STUDIO CREATE MY ACCOUNT THERE THEN I GENERATE A NEW API KEY AFTER THAT I CREATED .ENV FILE IN MY VS CODE COPY THAT API AND PASTE INTO THE .ENV FILE

-- THEN IN CONFIG.PY I LOAD MY .ENV FILE AND EXTRACT THE VARIBLE IN WHICH I STORE MY API KEY 

-- THEN IN LLM_SERVICE.PY I GIVE THAT TOKEN TO GENERATIVE AI MODEL (gemini-2.5-flash) AND CREATED A FUNCTION WHERE THE USER WILL SEND HIS/HER PROMPT AND MODEL WILL RETURN THE RESPONSE AND IF RESPONSE TIME WILL TAKE MORE THAN 60 SECONDS IT WILL RAISE THE HTTPEXCEPTION 500




3- HOW ERRORS ARE HANDLED :

-- I USED THREE HTTPEXCEPTION CODES 400, 422, 500

-- I USED 400 WHERE THE USER WILL SEND THE WRONG PROMPT ETC

-- I USED 422 CODE WHICH PYDANTIC AUTOMATICALLY HANDLING 

-- I USED 500 CODE WHERE THE API IS NOT WORKING OR IT WILL TAKE MORE TIME(60 SECONDS) TO RESPONSE


4- AUTHENTICATION STEPS & DATABASE CONNECTION :

-- I CREATED THE PROPER PRODUCTION LEVEL FOLDER STRUCUTRE. 

-- I USED POSTGRESQL TO STORE THE USER SIGNUP DATA AND LLM HISTORY OF PROMPTS AND RESPONSE

-- USED JWT TOKEN FOR AUTHENTICATION AND HASHED THE PASSWORD WHILE STORING THE SIGNUP DETAILS 

-- USED AUTHENTICATION WHILE LOGIN AND PROTECT THE ROUTES


5- TESTING :

* duplicate signup email
* wrong login password
* accessing chat without token
* sending empty prompt
* viewing chat history

6- FOLDER STRUCTURE :  


 ├── app/
 │    ├── main.py
 │    ├── database.py
 │    ├── models.py
 │    ├── schemas.py
 │    ├── auth.py
 │    ├── routes/
 │    │     ├── auth_routes.py
 │    │     ├── chat_routes.py
 │    ├── services/
 │    │     ├── llm_service.py
 │    ├── core/
 │          ├── config.py
 ├── .env
 ├── requirements.txt
 └── README.md