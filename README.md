# 🎵 Chinook SQL Music Store Agent

This project was developed for the **Akaike Round 2** technical challenge. It features an intelligent, LLM-powered assistant designed to democratize data access by allowing users to query the **Chinook Music Database** using natural language.

**Developer Information:**

* **Name:** Harish R
* **Roll No:** 23ad046
* **Email:** harish.r2023ai-ds@sece.ac.in

---

## 📂 Project Structure

The repository is organized into a modular architecture to ensure clear separation between the agent logic, database utilities, and tools.


---

## 🚀 Features & Capabilities

Built using **LangChain** and the **ReAct pattern**, this agent follows a "Think-Act-Observe" loop to solve complex queries.

* 
**Autonomous Schema Discovery**: Uses the `get_schema` tool to inspect the 11 database tables and their complex relationships (e.g., Artists → Albums → Tracks).


* 
**Multi-Step Reasoning**: Capable of handling aggregation, joins, and complex filtering (e.g., "Which employee made the most sales in 2013?").


* 
**Safety & Validation**: Every generated query is checked via `validate_sql` to block dangerous keywords like `DROP` or `DELETE` and ensure valid SQLite syntax.


* 
**Human-Readable Formatting**: Transforms raw database rows into natural language answers using the `format_results` tool.



---

## 🔍 Workflow Example

The agent processes questions through the following pipeline:

1. 
**Understand**: Analyzes the user's intent.


2. 
**Inspect**: Calls `get_schema` to identify relevant tables like `Invoice` or `Customer`.


3. 
**Generate & Validate**: Drafts a safe `SELECT` query.


4. 
**Execute**: Runs the query against the SQLite engine.


5. 
**Respond**: Provides a friendly summary of the findings.



---

## 💻 IMAGES
    <p align="center">
    <img src="D:\Akaike\backend\Screenshot 2026-02-13 162330.png" alt="Agent output" width="600">
    </p>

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
Add your `GROQ_API_KEY` to the `.env` file.

---

## 🛡️ Security & Constraints

* 
**Read-Only Access**: Strictly limited to `SELECT` operations to prevent data modification.


* 
**No Pre-built Agents**: This system utilizes custom-built tool logic and a manual ReAct implementation rather than pre-configured SQL agents.
