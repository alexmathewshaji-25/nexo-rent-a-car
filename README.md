# 🚗 Nexo – Rent a Car

Nexo – Rent a Car is a web-based car rental management system built using **Django**.\
It allows users to browse available cars, request rentals, and track booking status, while admins manage cars and approve or complete rental requests.

---

## ✨ Features

### 👤 User

- User registration & login
- View available cars
- Request car rentals
- View rental status (Pending / Approved / Returned)

### 🛠️ Admin

- Add, edit, and delete cars
- View all rental requests
- Approve or reject rental requests
- Mark cars as returned

---

## 🧱 Tech Stack

- **Backend:** Django (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Authentication:** Django Auth
- **Version Control:** Git & GitHub

---

## 📂 Project Structure

```
nexo-rent-a-car/
├── nexo/
│   ├── models.py
│   ├── views/
│   ├── templates/
│   └── static/
├── project/
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 📁 Media Folder Setup (Important)

This project uses a **media/** folder to store uploaded car images.

Before running the project locally, make sure you:

1. Create a folder named **media** in the project root
2. Inside it, create a subfolder named **cars**

```
media/
└── cars/
```

🔹 The **media/** folder should NOT be pushed to GitHub. Add the following line to your **.gitignore** file:

```
media/
```

This ensures uploaded images stay local and do not break deployment.

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/alexmathewshaji-25/nexo-rent-a-car.git
cd nexo-rent-a-car
```

### 2️⃣ Create virtual environment

```bash
python -m venv nexo_env
source nexo_env/bin/activate   # Linux / Mac
nexo_env\Scripts\activate      # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Create superuser

```bash
python manage.py createsuperuser
```

### 6️⃣ Run server

```bash
python manage.py runserver
```

Open: [**http://127.0.0.1:8000/**](http://127.0.0.1:8000/)

---

## 🔐 Admin Access

- Login using superuser credentials
- Admin dashboard available at:

```
/admin-dashboard/
```

---

## 🎓 Academic Note

This project was developed as part of a Full Stack Development \*\* academic project\*\* to demonstrate:

- Django MVC architecture
- Authentication & authorization
- Database relationships
- Real-world rental workflow logic

---

## 👨‍💻 Author

**Alex Mathew Shaji**\
MSC Data Science Student\
Christ University BYC\
LinkedIn URL : [https://www.linkedin.com/in/alex-mathew-shaji-827b35357/](https://www.linkedin.com/in/alex-mathew-shaji-827b35357/)

---

## 📜 License

This project is for educational purposes.

