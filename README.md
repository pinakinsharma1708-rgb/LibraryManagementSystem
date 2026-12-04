Library Management System
This is a simple structure of the library management system.

A simple Python CLI I built to manage library books, members, and borrowing — no database needed, just JSON storage.

Features

Add/remove books, register members
Issue and return books (with availability checks)
Search by title/author
View all books and members
Saves data to library_data.json


Run It

python library_management_system.py

No dependencies beyond the Python standard library (3.6+).

Notes

Single-user CLI tool, no due dates/fines yet, all data in one JSON file good for a small personal library.
