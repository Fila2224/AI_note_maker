# AI Personal Notes

An AI-powered personal notes application built with **Python, SQLite, and Google's Gemini API**.

The application allows users to store notes under different tags and ask questions about their notes. Gemini automatically determines which tag is relevant to the question, retrieves the corresponding notes from SQLite, and generates an answer based on the stored information.

## Features

* 📝 Create and store personal notes
* 🏷️ Organize notes using tags
* 🤖 Automatically select the most relevant tag using Gemini
* 🔎 Retrieve relevant notes from SQLite
* 💬 Ask AI questions about stored notes
* 💾 Store AI responses in a separate database
* 🔐 Store the Gemini API key using environment variables
* 🔄 Interactive CLI interface

## How It Works

The application uses a two-step AI workflow:

```text
User Question
      ↓
Gemini selects the relevant tag
      ↓
SQLite searches for notes with that tag
      ↓
Relevant notes are sent to Gemini
      ↓
Gemini generates an answer
      ↓
The response is stored in AI memory
```

This allows the application to provide answers based on the user's own stored information instead of relying only on the model's general knowledge.

## Technologies

* **Python**
* **SQLite**
* **Google Gemini API**
* **google-genai**
* **python-dotenv**

## Project Structure

```text
AI-Personal-Notes/
│
├── main.py
├── database.db
├── memory.db
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

> `.env`, database files, and other sensitive/local files should not be uploaded to GitHub.

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd AI-Personal-Notes
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

Create a file named `.env` in the project directory:

```env
API_KEY=your_gemini_api_key
```

The API key should **never be hard-coded into the Python source code or committed to GitHub**.

### 5. Run the application

```bash
python main.py
```

## Usage

After starting the application, the CLI provides options for interacting with the notes.

```text
1 = Make note
2 = Ask AI
3 = Show notes
```

### Creating a note

The application asks for:

```text
Enter tag of a note:
Enter text of a note:
```

For example:

```text
Tag: Python
Text: Python functions can return values using the return statement.
```

### Asking AI

The user can ask a question such as:

```text
What does return do in Python?
```

Gemini determines that the **Python** tag is relevant, SQLite retrieves the corresponding notes, and Gemini generates an answer using those notes.

## Database

The project currently uses two SQLite databases.

### `database.db`

Stores the user's notes:

```text
memory
-----------------------------
number
info
title
```

### `memory.db`

Stores AI-related information and responses:

```text
AI_memory
-----------------------------
number
info
title
```

## Security

The Gemini API key is loaded from an environment variable:

```python
API_KEY = os.getenv("API_KEY")
```

The `.env` file should be included in `.gitignore`:

```gitignore
.env
venv/
__pycache__/
*.db
```

Never publish your actual API key on GitHub.

## Future Improvements

Planned improvements include:

* [ ] Better input validation
* [ ] Error handling for API requests
* [ ] Improved database structure
* [ ] AI conversation history viewer
* [ ] Support for multiple relevant tags
* [ ] Better prompt structure
* [ ] Separate service/database layers
* [ ] FastAPI backend
* [ ] Unit tests
* [ ] More advanced retrieval methods

## Learning Goals

This project was created as a practical Python/AI learning project.

It demonstrates:

* Python functions and program structure
* SQL and SQLite
* Database queries
* Environment variables
* API integration
* Prompt engineering
* AI-based classification
* Retrieval of relevant user data
* AI-generated responses
* Basic AI application architecture

## License

This project is intended primarily as a learning and portfolio project.
