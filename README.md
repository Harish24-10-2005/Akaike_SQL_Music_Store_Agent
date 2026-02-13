# 🎵 Chinook SQL Music Store Agent

This project was developed for the **Akaike Round 2** technical challenge. It features an intelligent, LLM-powered assistant designed to democratize data access by allowing users to query the **Chinook Music Database** using natural language. 

**Developer Information:**

* **Name:** Harish R
* **Roll No:** 23ad046
* **Email:** harish.r2023ai-ds@sece.ac.in

---

## 📂 Project Structure

The repository is organized into a modular architecture to ensure clear separation between the agent logic, database utilities, and tools. 

```text
backend/
├── Agent/
[cite_start]│   └── Agent.py          # MusicStoreAgent class & ReAct logic [cite: 30, 46]
├── DataBase/
[cite_start]│   ├── setup.py          # SQLite connection & LangChain SQL config [cite: 25]
[cite_start]│   └── Chinook_Sqlite.sqlite  # The digital media store dataset [cite: 9, 11]
├── Tools/
[cite_start]│   └── sql_tools.py      # get_schema, execute_sql, validate_sql tools [cite: 28]
[cite_start]├── main.py               # Application entry point [cite: 46]
├── .env                  # Environment variables (GROQ_API_KEY)
[cite_start]└── requirements.txt      # Project dependencies [cite: 46]

```

---

## 🚀 Features & Capabilities

Built using **LangChain** and a custom **ReAct pattern**, this agent follows a "Think-Act-Observe" loop to solve complex queries. 

* 
**Autonomous Schema Discovery**: Uses the `get_schema` tool to inspect the 11 database tables and their relationships (e.g., Artists → Albums → Tracks). 


* 
**Multi-Step Reasoning**: Handles aggregation, joins, filtering, and ranking (e.g., "Top 5 best-selling genres"). 


* 
**Safety & Validation**: Every query is checked via `validate_sql` to block dangerous keywords like `DROP` or `DELETE` and ensure valid SQLite syntax. 


* 
**Human-Readable Formatting**: Transforms raw database rows into natural language answers using the `format_results` tool. 



---

## 🔍 Workflow Example


The agent processes questions through the following pipeline:

1. 
**Understand**: Analyzes the user's intent. 


2. 
**Inspect**: Calls `get_schema` to identify relevant tables. 


3. 
**Generate & Validate**: Drafts a safe `SELECT` query. 


4. 
**Execute**: Runs the query against the SQLite engine. 


5. 
**Respond**: Provides a friendly summary of the findings. 



---

## 📊 Sample Execution

<p align="center">
<img src="Screenshot 2026-02-13 162330.png" alt="Agent Execution Sample" width="700">
</p>

---

## 💻 Setup & Installation

1. **Navigate to the backend folder**:
```bash
cd backend

```


2. **Set up the environment**:
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

```


3. **API Configuration**:
Create a `.env` file and add: `GROQ_API_KEY=your_api_key_here`.

---

## 🛡️ Security & Constraints

* 
**Read-Only Access**: Strictly limited to `SELECT` operations to prevent data modification. 


* 
**No Pre-built Agents**: As per technical requirements, this system uses custom-built tools and manual logic rather than `create_sql_agent()`. 



---

**Would you like me to help you verify that the image displays correctly on your GitHub page once you push this update?**
