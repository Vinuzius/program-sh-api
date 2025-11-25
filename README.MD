🛠️ Phase 1: System Prerequisites

Before touching the code, your new machine needs the basic tools.

Install Python 3.12:

```
sudo apt update
sudo apt install python3.12 python3.12-venv
```

Install PostgreSQL:
```
sudo apt install postgresql postgresql-contrib
```

Install System Libraries (Optional but Recommended): To avoid errors installing database drivers later, install these C-libraries:
```
sudo apt install libpq-dev python3-dev build-essential
```


🐘 Phase 2: Database Setup
You need to prepare PostgreSQL to receive your data.

Access PostgreSQL:

```
sudo -u postgres psql
```

Create User and Database: Run these SQL commands one by one:
```
-- Create the user 'admin' with password 'admin'
CREATE USER admin WITH PASSWORD 'admin';

-- Create the database 'program_sh' owned by 'admin'
CREATE DATABASE program_sh OWNER admin;

-- Grant privileges (optional, but good practice)
GRANT ALL PRIVILEGES ON DATABASE program_sh TO admin;
```

Create the Schema: Connect to your new database and create the sh schema (folder):

```
\c program_sh
CREATE SCHEMA IF NOT EXISTS sh;
ALTER DATABASE program_sh SET search_path TO sh;
\q
```


🐍 Phase 3: Python Environment Setup
Now, let's set up your project folder.

Navigate to your project folder:

```
cd ~/Documents/your-project-folder
```

Create the Virtual Environment:

```
python3.12 -m venv venv
```

Activate the Environment:
```
source venv/bin/activate
(You should see (venv) in your terminal prompt).
```

Install Dependencies: Since you have the system libraries installed (Phase 1, step 3), you can install the packages.

```
pip install fastapi uvicorn sqlmodel psycopg python-dotenv
(If this fails, use psycopg-binary instead of psycopg).
```


⚙️ Phase 4: Configuration
Create the .env file: Create a file named .env next to main.py and add your database connection string:
```
DATABASE_URL="postgresql+psycopg://admin:admin@localhost:5432/program_sh"
```


🚀 Phase 5: Initialization & Launch
Create Tables: Run your initialization script to create the tables inside the database.

```
python init_db.py
```
Success if you see: "Tabelas criadas com sucesso."

Start the Server:
```
uvicorn main:app --reload
```
Test: Open your browser to http://127.0.0.1:8000/docs.