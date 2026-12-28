<div align="center">

# COVID-19 Data App

**A web app to explore COVID-19 data by country, with a secure login and an AI assistant.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

</div>

---

## About

This app lets registered users search, chart and edit COVID-19 figures for countries around the world. It is made for students and anyone who wants to compare countries and continents. The data comes from the [disease.sh](https://disease.sh/) API and shows cumulative totals per country.

## Features

- **Secure login**: registration and sign-in with bcrypt-hashed passwords
- **SQLite database**: add, read, edit and delete records with parameterised queries
- **Data page**: search, filter and sort the records
- **Dashboard**: key numbers and charts by country or continent
- **Manage page**: add, edit and delete rows
- **Ask AI page**: questions about a summary of the data, answered through Groq

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Groq (`openai/gpt-oss-120b`), using the `openai` library |
| Tests | pytest |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/joseeph1703/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
.venv\Scripts\activate             # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

Running `load_data.py` again replaces the records with the downloaded data.

### Configuration

The Ask AI page needs a free key from [console.groq.com](https://console.groq.com). Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your key. **Never commit this file.**

```toml
AI_API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open **Data** to search and sort the records.
3. Open **Dashboard** to compare countries or continents.
4. Open **Manage** to add, edit or delete records.
5. Open **Ask AI** to ask questions about the data.

## Project Structure

```text
CST1510_CW2/
├── main.py              # Home page: register and log in
├── pages/
│   ├── 1_Data.py        # Search, filter and sort
│   ├── 2_Dashboard.py   # Metrics and charts
│   ├── 3_Manage.py      # Add, edit and delete
│   └── 4_Ask_AI.py      # AI chat
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # Registration and login
│   ├── records.py       # Functions for the records
│   ├── session.py       # Login state and page protection
│   └── ai.py            # Data summary and AI call
│   └── stats.py         # CovidStats class for the dashboard
├── tests/
│   └── test_project.py  # Automated tests
├── DATA/                # raw.csv and the local database
├── auth.py              # Week 9 terminal version of the login
├── fetch_data.py        # Downloads and cleans the data
├── load_data.py         # Loads the data into SQLite
├── requirements.txt
└── README.md
```

## Tests

```bash
python -m pytest tests -v
```

The 14 tests cover registration, login, passwords, the database functions, the statistics class and the AI helper. They need no internet connection and no API key.

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- SQL values are passed as **parameters**, and column names are checked against the real list, to prevent SQL injection.
- The API key is kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and stop for logged-out users.

## Author

**Joseph kalala Muyumba** · Student ID: M01086569 · [GitHub](https://github.com/joseeph1703)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [disease.sh](https://disease.sh/) open COVID-19 API
- **Course material:** much of the code follows the CST1510 weekly labs
- **Libraries:** [requests](https://requests.readthedocs.io/), [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/), [openai](https://pypi.org/project/openai/), [pytest](https://docs.pytest.org/)
- **Generative AI:** Claude (Anthropic) was used for explanations, debugging, some exercise code and drafting this README