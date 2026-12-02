# 🎓 Student Performance System

A simple **console-based Python application** to manage student records. You can add students, view all records, rank students by marks, and search a student by roll number. The program includes input validation so wrong inputs don't crash it.

---

## ✨ Features

- ➕ **Add Students**: add multiple students in one go (roll number, name, marks)
- 📋 **Display Students**: view all stored student records
- 🏆 **Student Ranking**: students sorted by marks (highest to lowest)
- 🔍 **Search Student**: find a student by roll number
- ✅ **Input Validation**:
  - Only integers accepted for numeric inputs
  - Roll number must be positive and unique
  - Name cannot be empty and must contain only alphabets and spaces
  - Marks must be between 0 and 100

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Storage:** In-memory (Python list)
- **Libraries:** None (only built-in functions)

---

## 🚀 How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/<dakshrajsinghrathore3-code>/<Student-Performance-System
>.git
   cd <Student-Performance-System
>
   ```

2. **Make sure Python 3 is installed**
   ```bash
   python --version
   ```

3. **Run the program**
   ```bash
   python student_system.py
   ```

---

## 📖 Usage

When you run the program, you will see this menu:

==============================

 STUDENT PERFORMANCE SYSTEM
 
==============================
1. Add Student
2. Display Students
3. Show Student Ranking
4. Search Student
5. Exit
```

Enter the number of the option you want and follow the prompts.

### Sample Output

```
----- STUDENT RANKING -----
Rank    Roll No  Name     Marks
1       2        Aman     95/100
2       1        Riya     88/100
3       3        Karan    76/100
```

---

## 📂 Project Structure

```
├── student_system.py   # Main source code
└── README.md           # Project documentation
```

---

## ⚠️ Limitations

- Data is stored **in memory only**, so all records are lost when the program exits.
- Names with special characters or numbers are not allowed.

---

## 🔮 Future Improvements

- Save and load data using a file (CSV / JSON) or database
- Edit and delete student records
- Add multiple subjects and calculate percentage / grade
- Build a GUI version (Tkinter) or web version

---

## 🤝 Contributing

Suggestions and improvements are welcome! Feel free to fork this repo and open a pull request.

---

## 👨‍💻 Author

**Dakshraj Singh Rathore**
GitHub: [@dakshrajsinghrathore3-code](https://github.com/dakshrajsinghrathore3-code)

---

⭐ If you found this project helpful, consider giving it a star!
