# Team Room — Task Management & Collaboration

A lightweight team-management system built with **Django** and **Python**.
Managers can create work rooms, invite engineers, manage tasks, and communicate using a simple in-room chat.

## Features
- Authentication: Login & Signup ==> Logout
- Rooms & Access: Managers create rooms; join via Room ID; Admin panel for managing users & rooms; Soft-Deactivation (close room without deleting it)
- User Profile: Update username and profile image
- Inside each Room (3 Tabs): Members / Todo List (All/Active/Completed) / Chat
- Pagination: 2 rooms per page

## Tech Stack
- Django (Function-based views)
- Django ORM
- SQLite (MVP)
- HTML / CSS / Bootstrap
- JavaScript (Fetch API)

## Project Structure :

rooms_project
│── my_project/ 
│── rooms
│── chat
│── todo
│── templates/
│── static/
│── requirements.txt
│── README.md
│── manage.py
