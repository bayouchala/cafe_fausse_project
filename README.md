# Café Fausse Website

This is a full-stack web application for Café Fausse, a fine-dining establishment, built according to the provided Software Requirements Specification (SRS).

## Technologies Used

*   **Frontend:** React (with JSX), CSS (Flexbox/Grid for responsiveness)
*   **Backend:** Flask, PostgreSQL
*   **Database ORM:** Flask-SQLAlchemy

## Features

### Web Pages (Frontend)

*   **Home Page:** Prominently displays "Café Fausse," contact information, hours, and navigational links. Includes high-quality images and a consistent theme.
*   **Menu Page:** Detailed menu segmented by categories (Starters, Main Courses, Desserts, Beverages) with descriptions and prices.
*   **Reservations Page:** Features a reservation form with fields for customer name, email, phone number, number of guests, and time slot selection. Integrates with the backend reservation system, validates availability, and displays success/error messages.
*   **About Us Page:** Provides the restaurant's history, mission, and founder profiles (Chef Antonio Rossi and Maria Lopez), highlighting commitment to quality and creativity.
*   **Gallery Page:** Showcases high-resolution images of the restaurant's interior, dishes, and special events. Includes a lightbox feature for enlarged viewing, displays awards, and positive customer reviews.

### Backend Functionality (API Endpoints)

*   **Email Newsletter Signup:** API endpoint to subscribe visitors to a newsletter, with email format validation. Stores submitted emails in the PostgreSQL database.
*   **Reservation System:** API endpoints for:
    *   Creating new customer records if they don't exist.
    *   Checking table availability for selected time slots.
    *   Assigning random tables (from a total of 30) when a slot is available.
    *   Returning confirmation or error messages to the user.
*   **Database:** PostgreSQL database with `Customers` and `Reservations` tables.

## Setup and Deployment

### 1. Database Setup (PostgreSQL)

Before running the application, you need to have a PostgreSQL database set up.

1.  **Install PostgreSQL:** If you don't have PostgreSQL installed, download and install it from [https://www.postgresql.org/download/](https://www.postgresql.org/download/).
2.  **Create a Database:** Open your PostgreSQL client (e.g., `psql` or `pgAdmin`) and create a new database.
    ```sql
    CREATE DATABASE cafefausse_db;
    CREATE USER your_db_user WITH PASSWORD 'your_db_password';
    GRANT ALL PRIVILEGES ON DATABASE cafefausse_db TO your_db_user;
    ```
    **Replace `your_db_user` and `your_db_password` with your desired credentials.**

### 2. Backend Setup

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```
2.  **Create a Python virtual environment (recommended):**
    ```bash
    python -m venv venv
    ```
3.  **Activate the virtual environment:**
    *   On macOS/Linux:
        ```bash
        source venv/bin/activate
        ```
    *   On Windows:
        ```bash
        venv\Scripts\activate
        ```
4.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
5.  **Create a `.env` file:** In the `backend/` directory, create a file named `.env` and add your database connection string and a secret key:
    ```
    DATABASE_URL="postgresql://your_db_user:your_db_password@localhost:5432/cafefausse_db"
    SECRET_KEY="a_super_secret_key_for_flask_sessions"
    ```
    **Make sure to replace `your_db_user` and `your_db_password` with the credentials you set up in step 1.** The `SECRET_KEY` should be a long, random string.
6.  **Run the Flask application:**
    ```bash
    flask run
    # Or, if running directly:
    python app.py
    ```
    The backend API will typically run on `http://localhost:5000`.

### 3. Frontend Setup

1.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```
2.  **Install dependencies:**
    ```bash
    npm install
    ```
3.  **Place images:** Ensure the provided image files are located in `frontend/public/images/`.
    *   `interior_ambiance_1.jpg`
    *   `interior_ambiance_2.jpg`
    *   `ribeye_steak.jpg`
    *   `special_event.jpg`
4.  **Run the React application:**
    ```bash
    npm start
    ```
    The frontend application will typically open in your browser at `http://localhost:3000`.

## Important Notes

*   **CORS:** The backend is configured with `Flask-CORS` to allow requests from the frontend during development (running on different ports).
*   **Database Migration:** For production environments, you would typically use a tool like Flask-Migrate for managing database schema changes. For this simple app, `db.create_all()` is sufficient for initial setup.
*   **Environment Variables:** For security and flexibility, always use environment variables (`.env` files) for sensitive information like database credentials and secret keys. Do not hardcode them in your codebase.
*   **Styling:** Basic CSS is provided in `frontend/src/index.css`. For a more robust and scalable solution, consider using a CSS framework (like Bootstrap, Tailwind CSS) or a CSS-in-JS library.
*   **Error Handling:** The current error handling is basic. In a production application, more comprehensive error logging and user-friendly error messages would be implemented.
*   **User Authentication/Authorization:** The SRS does not specify user accounts or admin access. This implementation focuses on the public-facing aspects. For admin functionalities, a robust authentication and authorization system would be required.
*   **Image Optimization:** For a production website, images should be optimized for web delivery (e.g., compressed, served in modern formats like WebP) to ensure fast loading times (NFR-1).