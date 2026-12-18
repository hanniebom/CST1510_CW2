About

Built for the Cyber Security lane of CST1510, this app lets registered users browse, filter, chart, and manage global COVID-19 country figures while handling accounts and SQL queries safely. It is aimed at students and markers exploring public health data fetched from the Disease.sh REST API (https://disease.sh/v3/covid-19/countries) and saved in DATA/raw.csv.

Features

• Secure login – registration and sign-in with salted bcrypt-hashed passwords and uniform login error messages
• SQLite database – create, read, update, and delete functions using parameterised ? queries and column allow-listing
• Data page – column search filter and full-height table view built with Streamlit
• Dashboard page – total record count, grouped top-10 bar chart, and line chart across records
• Manage page – tabbed Add, Update, and Delete forms targeting rows by SQLite row_id
• External data – fetched and cleaned from the Disease.sh countries API via fetch_data.py

Tech Stack


Area	Tools
Language
	Python 3.11
Web app
	Streamlit
Database
	SQLite
Security
	bcrypt, .gitignore rules
Data
	pandas, requests
Testing
	pytest

Tech StackExport to Sheets

Getting Started

Prerequisites: Python 3.11+ and Git.
bash
git clone https://github.com/hanniebom/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run Main.py
Use code with caution.
To run the automated test check against an in-memory SQLite database:
bash
pip install pytest
python -m pytest -v
Use code with caution.

Configuration

Local database files, environment folders, and any secret files (DATA/users.txt, secrets.toml, DATA/app.db, .venv/, __pycache__/, and .pytest_cache/) are listed in .gitignore. Never commit secrets.toml or DATA/app.db.

Usage

1. Register a new account (password of at least 8 characters) and log in on Main.py.
2. Open the Data page to pick a column and filter rows using Contains text.
3. Open the Dashboard page to view total records, grouped top-10 bar charts, and numeric line charts.
4. Open the Manage page to add, update, or delete rows using row_id.

Project Structure

Show Code
Download diagram SVG

Security

• Passwords are hashed and salted with bcrypt; plain-text passwords are never stored.
• All SQL values use parameterised ? queries, and column names are checked against get_columns() to prevent SQL injection.
• Local secrets, database files, and caches (DATA/users.txt, secrets.toml, DATA/app.db, .venv/, __pycache__/, .pytest_cache/) are listed in .gitignore.
• Protected pages call require_login() using st.session_state and stop logged-out users with st.stop().

Deployment

Deployed on Streamlit Community Cloud: https://hanniebom-cst1510-cw2-main-d41p28.streamlit.app/
1. Push the repository to GitHub with requirements.txt in the project root.
2. Create a new app at share.streamlit.io and select Main.py.
3. On first boot, Main.py creates the users table and loads DATA/raw.csv into records automatically if empty.

Author

Hania Sherif · M01091085 · GitHub
Built for CST1510, Middlesex University.

Acknowledgements

• Data: Disease.sh COVID-19 Countries API
• Libraries: requests, Streamlit, bcrypt, pandas
• Generative AI: Used within the AMBER assistive scope for debugging Windows setup and dashboard chart issues, checking .gitignore and report structure, and formatting this README. All submitted code was run, tested, and understood by the author.
