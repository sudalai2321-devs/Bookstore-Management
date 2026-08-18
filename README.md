# Bookstore Management System
**Virtual Python Full Stack Internship Task**

### Student Information
- **Student Name**: Sudalai S.
- **Student ID**: DAS007550
- **Domain**: Python Full Stack
- **Internship ID**: 3228
- **Task Title**: Bookstore Management

---

### Project Overview
**Description:** 
Create a complete bookstore management system featuring a book catalog, inventory tracking, shopping cart, order processing, customer profile management, and sales reporting using the Django web framework.

### Domain Summary
The E-Commerce (Bookstore) domain involves managing the end-to-end lifecycle of book sales online. This includes presenting a digital catalog of books categorized by genres and authors, managing physical inventory levels, providing a seamless shopping cart and checkout experience, and handling user authentication for customer order tracking.

### Technologies Used
- **Backend Framework**: Django 6.1 (Python)
- **Database**: MySQL / SQLite (via Django ORM)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Icons**: Bootstrap Icons
- **Data Population**: OpenLibrary API (for book covers)
- **Version Control**: Git & GitHub

### How I Completed This Task
I completed this task by structuring the project into logical components and following best practices for Django development:
1. **Database Design**: Implemented a comprehensive `models.py` schema including `Book`, `Author`, `Genre`, `Cart`, `Order`, and `Review` models with appropriate relationships (Foreign Keys, One-to-Many).
2. **User Authentication**: Integrated Django's built-in authentication system for secure user registration, login, and session management.
3. **Core Functionality**: Developed views to handle catalog filtering, searching, cart updates (adding, increasing/decreasing quantity), and order processing (checkout simulation).
4. **UI/UX Design**: Built responsive and modern frontend templates using Bootstrap 5, featuring a dynamic hero section, interactive product cards with hover effects, and a clean shopping cart interface.
5. **Data Population**: Created a Python script to automatically seed the database with sample genres, authors, and books, and fetched real cover images dynamically using the OpenLibrary API.

### Outcome
The task was completed successfully with all requirements met. The application is fully functional, capable of handling the entire customer journey from browsing the catalog to placing an order, while accurately updating inventory stock levels and maintaining order history.
