# 🛒 Groceries List Manager

A simple, lightweight command-line application for managing your grocery shopping list. Built with Python, this project demonstrates fundamental programming concepts including list manipulation, user input validation, and modular code organization.

## ✨ Features

- **Add Items**: Easily add new items to your grocery list
- **Remove Items**: Remove items from your list when no longer needed
- **View List**: Display all items on your grocery list in an organized format
- **Input Validation**: Prevents duplicate items and invalid entries
- **Intuitive UI**: Simple command-line interface with clear instructions
- **Error Handling**: Graceful error messages for invalid operations

## 📋 Requirements

- Python 3.7 or higher

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/joeEssam/grocories-list-project.git
cd grocories-list-project
```

2. No external dependencies are required—the project uses only Python's standard library.

## 💻 Usage

Run the application from the project directory:

```bash
python main.py
```

### Commands

Once the application starts, you'll see the following menu:

```
1 → To add an item
2 → To remove an item
3 → To list all items
0 → To exit the program
```

**Example Workflow:**
```
welcome to groceries 

========================================
=========================================
1 -> To add an item
2 -> To remove an item
3 -> To list all items
0 -> To exit the program
=========================================

Choose (1 / 2 / 3 / 0): 1
what is the item you wanna add : milk
the item milk has been added

Choose (1 / 2 / 3 / 0): 3
the groceries list is :
1- Milk

Choose (1 / 2 / 3 / 0): 0
========================================
thank you for using groceries list program
exiting the program
```

## 📁 Project Structure

```
grocories-list-project/
├── main.py                          # Application entry point
├── funcs/                           # Package containing core functionality
│   ├── __init__.py                  # Package initialization
│   ├── GroceriesListFuncs.py       # Core business logic functions
│   └── UI.py                        # User interface and input handling
└── README.md                        # This file
```

### Module Descriptions

- **main.py**: Main application controller that orchestrates the program flow and user interactions
- **GroceriesListFuncs.py**: Contains core functions for managing the grocery list (validation, add, remove, display)
- **UI.py**: Handles user interface elements including choice validation and instruction display

## 🔧 How It Works

1. **Validation**: The application validates user input and prevents empty or duplicate items
2. **Storage**: Items are stored in a Python list and persist during the session
3. **Display**: Items are displayed with numbering and proper capitalization
4. **Error Handling**: Try-except blocks handle edge cases gracefully

## 🎓 Learning Outcomes

This project is excellent for learning:
- Python fundamentals (functions, lists, loops)
- User input handling and validation
- Error handling with try-except blocks
- Modular code organization with packages
- Type hints for function parameters
- Control flow and conditionals

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

joeEssam

## 🤝 Contributing

Contributions are welcome! Here are some potential improvements:
- Add persistent storage (file-based or database)
- Implement quantity tracking for items
- Add category organization
- Create a graphical user interface (GUI)
- Add unit tests
- Implement item search functionality

Feel free to fork the repository and submit pull requests with improvements!

## 📧 Support

If you encounter any issues or have suggestions, please open an issue on the repository.

---

**Happy shopping! 🛒**
