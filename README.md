# 👨‍💼 PYTHON-MYSQL-CRUD

A beginner-friendly command-line CRUD application built with **Python** and **MySQL**. Manage employee records interactively through a simple terminal menu — add, view, update, and delete employees stored in a local MySQL database.

---

## 👤 Author

**Protorthi Saha**

---

## 📋 Features

- Add a new employee record (ID, Name, Department, Salary)
- View all employees in a formatted table
- Update an existing employee's name, department, or salary
- Delete an employee record by ID

---

## 🛠️ Prerequisites

Make sure the following are installed on your system before running the project:

- [Python 3.x](https://www.python.org/downloads/)
- [MySQL Community Server](https://dev.mysql.com/downloads/mysql/)

---

## 📦 Installation

**1. Clone the repository**

```bash
git clone https://github.com/ProtorthiSaha2006/PYTHON-MYSQL-CRUD.git
cd PYTHON-MYSQL-CRUD
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

> `requirements.txt` contains:
> ```
> mysql-connector-python
> python-dotenv
> tabulate
> ```

---

## 🔐 Environment Variables

This project uses a `.env` file to keep your database credentials secure and out of the code.

Create a `.env` file in the root of the project folder with the following contents:

```env
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=your_database_name
```

> ⚠️ The `.env` file is listed in `.gitignore` and will **never be uploaded to GitHub**. Never share it publicly.

---

## 🗄️ Database Setup

**1. Open MySQL** and create your database:

```sql
CREATE DATABASE your_database_name;
USE your_database_name;
```

**2. Create the EMP table:**

```sql
CREATE TABLE EMP (
    eno VARCHAR(20) PRIMARY KEY,
    ename VARCHAR(100) NOT NULL,
    dept VARCHAR(100) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL
);
```

> Make sure the database name here matches what you put in your `.env` file.

---

## ▶️ Running the Program

```bash
python main.py
```

---

## 🖥️ Menu Options

```
Employee Management Menu:
1. Add Employee
2. View all Employees
3. Update Employee
4. Delete Employee
5. EXIT
```

| Option | Description |
|--------|-------------|
| 1 | Add a new employee with ID, name, department, and salary |
| 2 | Display all employee records in a formatted grid table |
| 3 | Update an employee's name, department, or salary by ID |
| 4 | Delete an employee record by ID |
| 5 | Exit the program |

---

## 📁 Project Structure

```
PYTHON-MYSQL-CRUD/
│
├── main.py              # Main application script with menu and CRUD functions
├── connection_db.py     # Database connection logic using environment variables
├── .env                 # Your local DB credentials (never uploaded to GitHub)
├── .gitignore           # Ensures .env and other sensitive files are ignored
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

## ⚠️ Error Handling

- If the database connection fails, an error message is shown and the operation is safely skipped.
- Invalid field names during update are rejected before any query is executed.
- Non-numeric values entered for salary are caught and the user is prompted again.
- Every database operation uses `finally` to ensure the connection is always closed.

---

## 🧑‍💻 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3 | Core programming language |
| MySQL | Relational database for storing employee records |
| mysql-connector-python | Python driver to connect and interact with MySQL |
| python-dotenv | Loads database credentials securely from `.env` file |
| tabulate | Displays records in a clean formatted table in the terminal |

---

## 📝 License

This project is for personal learning purposes. Feel free to fork and experiment!
