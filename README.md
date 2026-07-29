## 🎯 Project Goal

Build a clean and modular Python application that automatically organizes files by extension while following software engineering best practices.

# 📂 Smart File Organizer

Automatically organize files into categorized folders based on their file extensions using Python.

---

## 📖 Overview

Smart File Organizer is a Python application that automatically organizes files inside a selected directory.

The program scans a folder, identifies each file by its extension, creates destination folders when necessary, and moves every file into the correct location.

During the process, it also:

- Prevents filename conflicts by generating unique names.
- Creates missing folders automatically.
- Displays progress while organizing files.
- Reports statistics after the process is completed.

This project was developed to practice Python fundamentals, clean code principles, modular programming, and the `pathlib` module.

---

## ✨ Features

- 📄 Organize files by extension
- 📁 Automatically create destination folders
- 🔄 Handle duplicate filenames safely
- 📊 Display organization progress
- 📋 Show summary statistics
- ⚙️ Modular project structure
- 🐍 Built with Python and `pathlib`

---

## 🏗️ Project Structure

```text
smart-file-organizer/
│
├── main.py
├── organizer.py
├── config.py
├── README.md
├── requirements.txt
└── .gitignore
```

### File Descriptions

| File | Responsibility |
|------|----------------|
| `main.py` | Starts the application. |
| `organizer.py` | Contains the file organization logic. |
| `config.py` | Stores file type mappings and statistics. |
| `README.md` | Project documentation. |
| `requirements.txt` | Python dependencies. |

---

## ⚙️ How It Works

1. The target directory is selected.
2. Every file inside the directory is scanned.
3. The file extension is identified.
4. The destination folder is determined using a dictionary.
5. Missing folders are created automatically.
6. Duplicate filenames are handled safely.
7. The file is moved to its destination.
8. Statistics are displayed after completion.

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/smart-file-organizer.git
```

Move into the project directory:

```bash
cd smart-file-organizer
```

Run the project:

```bash
python main.py
```

---

## ▶️ Usage

1. Specify the folder you want to organize.
2. Run the program.
3. The application automatically organizes supported file types into their corresponding folders.

---

## 📸 Example Output

```text
Moved: report.pdf (1/8)
Moved: photo.jpg (2/8)
Moved: archive.zip (3/8)

Organization Complete

Total Files : 8
Moved Files : 8
Renamed Files : 1
Errors : 0
```

---

## 🔮 Future Improvements

- Recursive folder scanning
- GUI support
- Drag & Drop interface
- Configuration file support
- Logging to a file
- Undo operation
- Unit tests
- File size statistics

---

## 🛠️ Technologies

- Python 3
- pathlib
- Git
- GitHub

---

## 👨‍💻 Author

**Musap Satan**

AI & Data Engineering Student

Learning Python, Software Engineering, and AI by building real-world projects.