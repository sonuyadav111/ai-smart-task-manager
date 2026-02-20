\# AI Smart Task Manager



This is a full-stack application built using Flask (Python) and React.



\## Features



\- User Registration

\- User Login with JWT Authentication

\- Create Tasks

\- View Tasks

\- AI-based Task Suggestions

\- Protected API routes



\## Tech Stack



Backend:

\- Python

\- Flask

\- Flask-JWT-Extended

\- SQLite Database

\- OpenAI API



Frontend:

\- React.js

\- Axios



\## How to Run



\### Backend



cd backend  

python -m venv venv  

venv\\Scripts\\activate  

pip install Flask Flask-SQLAlchemy Flask-CORS flask-jwt-extended openai python-dotenv  

python app.py  



Backend runs at:

http://127.0.0.1:5000



---



\### Frontend



cd frontend  

npm install  

npm start  



Frontend runs at:

http://localhost:3000



---



\## AI Usage



AI is used to:

\- Estimate task priority

\- Estimate completion time

\- Suggest actionable steps



A fallback response is implemented in case the external AI API fails.



---



\## Security



\- JWT authentication

\- Password hashing

\- Environment-based API key storage

\- Protected routes



---



Built for Associate Software Engineering Assessment.



