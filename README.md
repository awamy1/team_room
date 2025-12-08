# Team Room – Django Web Application

A collaborative Django web application that allows teams to create rooms, manage shared todos, and communicate through a real-time chat system powered by WebSockets via Django Channels.

This project highlights strong backend architecture, clean code separation, and solid understanding of asynchronous programming in Django.

---
🎥 Demo Video
- **YouTube Showcase:** https://youtu.be/vbnt_2d2I6o  

## 📸 Screenshots

![Login](my_project/screenshots/llogin.png)  
![Register](my_project/screenshots/register.png)  
![Logout](my_project/screenshots/logout.png)  
![Profile](my_project/screenshots/profile.png)  
![Home](my_project/screenshots/home.png)  
![Member](my_project/screenshots/members.png)  
![Todo](my_project/screenshots/todos.png)  
![Chat](my_project/screenshots/chat.png)  

---

## 🚀 Main Features

- 🔐 **Fully functional Authentication System**  
  Login / Register / Profile

- 🏠 **Rooms System**  
  Create and join rooms, view members, manage navigation

- ✔️ **Room-based Todo Management**  
  CRUD operations + clean modular templates

- 💬 **Real-time Chat using WebSockets**  
  Powered by Django Channels + asynchronous consumers

- 🎨 **Clean Template Structure**  
  Component-based templates & HTML partials

- 🧱 **Scalable Project Structure**  
  Separated apps → `accounts`, `todo`, `room`, `chat`

---

## 🧰 Tech Stack

- **Backend:** Django, Django Channels  
- **Realtime Tech:** WebSockets, Daphne  
- **Frontend:** HTML / CSS / Vanilla JS  
- **Database:** SQLite  
- **Environment:** Python 3.x, Virtualenv

---

## 📂 Project Structure

```bash
my_project/
├── accounts/
│   ├── templates/accounts/
│   │   └── auth_partials/
│   │       ├── login.html
│   │       ├── register.html
│   │   ├── auth.html
│   │   └── profile.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── chat/
│   ├── consumers.py
│   ├── routing.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── room/
│   ├── templates/room_partial/
│   │       ├── room.html
│   │       ├── members.html
│   │   └── room.html
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── todo/
│   ├── templates/todos_partials/
│   │         ├── create/
│   │         │   ├── create_todo.html
│   │         │   └── create_todo.js
│   │         └── todo/
│   │             ├── todo.html
│   │             └── todo.js
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── static/
├── manage.py
├── requirements.txt
└── README.md
```



---

## 📥 Installation & Setup

Copy–Paste and run from start to finish:

```bash
# 1) Clone the project
git clone https://github.com/awamy1/team_room.git
cd team_room

# 2) Create and activate virtual environment
python3 -m venv env
source env/bin/activate

# 3) Install project dependencies
pip install -r requirements.txt

# 4) Apply migrations
python manage.py migrate

# 5) Create superuser (optional)
python manage.py createsuperuser

# 6) Collect static files (needed for Channels + Daphne)
python manage.py collectstatic --noinput

# 7) Run the ASGI server
daphne -p 8000 my_project.asgi:application


▶️ Usage

Create an account

Enter or create a room

Add todos to the room

Chat instantly with members using WebSockets

Manage tasks collaboratively


📌 Why This Project Is Strong for Your CV

Shows experience with Django Channels (real-time apps)

Demonstrates backend architecture design

Highlights authentication & permissions logic

Clean modularized codebase

Includes both synchronous & asynchronous Django experience

Professional real-world style project
```

## 📧 Contact

If you'd discuss related topic, collaborate, or work offer:

- **LinkedIn:** [Abdulrahman El-Awamy](https://www.linkedin.com/in/abdulrahman-el-awamy-05a03b234/)
- **Email:** [abdelrhmanfathy28@gmail.com](mailto:abdelrhmanfathy28@gmail.com)
- **GitHub:** [awamy1](https://github.com/awamy1)

