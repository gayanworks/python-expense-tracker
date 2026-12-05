# Personal Expense Tracker

A simple, efficient Command-Line Interface (CLI) application built with Python to track daily expenses, view them with automatic date/time stamps, and manage or delete entries easily with persistent local storage.

## Features
- ➕ **Add Expenses:** Record amounts with custom categories and descriptions.
- 📅 **Automatic Date & Time:** Every expense automatically logs the exact date and time it was added.
- 📂 **View All Expenses:** See a clean list of all your recorded expenses along with the total money spent.
- 🗑️ **Delete Expenses:** Remove any incorrect or unwanted expense by choosing its serial number.
- 💾 **Persistent Storage:** Data is automatically saved locally using a JSON file (`expenses.json`) so nothing gets lost when you close the program.

## Tech Stack
- **Language:** Python 3
- **Built-in Modules:** `json`, `os`, `datetime` (No extra installation needed!)

## How to Run
1. Make sure you have Python installed on your computer.
2. Open your project folder in VS Code.
3. Open the terminal and run the following command:
   ```bash
   python tracker.py