# 🚌 Gurubus - Bus Booking System


### Key Features:
- **🔍 Smart Bus Search**: Quickly find buses based on where you are starting, where you want to go, and your travel date.

- **📊 Seat Management**: Automatically tracks total seats, booked seats, and remaining availability for every bus in the system.
- **🛡️ Secure Transactions**: Built with safety in mind to prevent double-booking of the same seat.

---

## 🛠️ Technology Stack

This project is built using modern, industry-standard technologies:
- **Python**: The core programming language known for its readability and power.
- **Django**: A high-level web framework that ensures the system is secure and scalable.
- **Django Rest Framework (DRF)**: Used to create the "bridge" (API) that allows a website or mobile app to talk to this backend.
- **SQLite**: A lightweight database used to store bus and booking information.

---

## 🚀 How to Get Started (For Developers)

If you'd like to run this project locally, follow these simple steps:

1. **Set up the environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Prepare the database**:
   ```bash
   python manage.py migrate
   ```

4. **Launch the system**:
   ```bash
   python manage.py runserver
   ```

The system will now be running at `http://127.0.0.1:8000/`.

---

## 📂 Project Structure

- **`busbookingsystem/`**: Contains the core logic for buses and bookings.
- **`config/`**: Contains the main settings and configuration for the entire project.
- **`db.sqlite3`**: The database where all the information is stored.

---

