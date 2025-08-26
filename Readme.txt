
##To setup project folder
##You’ve created the virtual environment successfully with

run this command in power cell : python -m venv venv

After that run this command in power cell : but activation with

##To Run the application
If you are inside the root folder (eg,. myproject/), run: python -m uvicorn app.main:app --reload

##Check this url for doc.
http://127.0.0.1:8000/docs

--------------------------------------

requirements.txt (for your scalable API project)

Here’s a good starting point:

fastapi==0.115.0
uvicorn[standard]==0.30.1
pydantic==2.9.0
sqlalchemy==2.0.34
databases==0.9.0
python-dotenv==1.0.1
httpx==0.27.0
passlib[bcrypt]==1.7.4
python-jose[cryptography]==3.3.0

🔹 Explanation

fastapi → The main framework 🚀

uvicorn[standard] → The ASGI server to run your app

pydantic → Data validation & models

sqlalchemy → ORM for database (PostgreSQL, MySQL, SQLite, etc.)

databases → Async DB connections

python-dotenv → For managing environment variables from .env file

httpx → To make async HTTP requests (good for calling 3rd party APIs)

passlib[bcrypt] → Password hashing (for authentication APIs)

python-jose[cryptography] → JWT tokens for secure login

✅ Usage

Save the above into a file called requirements.txt in your project root.

Then install everything:

pip install -r requirements.txt