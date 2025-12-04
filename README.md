# Portfolio Website

A responsive portfolio website built with Django and Tailwind CSS.

## Features

- **Project Showcase**: Display projects with details, tech stack, and live links.
- **Skills Display**: Categorized skills with icons.
- **Contact Form**: Visitors can send inquiries (stored in database).
- **Rating System**: 1-5 star rating for projects.
- **Responsive Design**: Works on mobile, tablet, and desktop.

## Tech Stack

- **Frontend**: HTML, Tailwind CSS (via CDN), JavaScript
- **Backend**: Python, Django
- **Database**: SQLite

## Setup

1. **Install Dependencies**

   ```bash
   pip install django pillow
   ```

2. **Database Setup**

   ```bash
   python manage.py migrate
   ```

3. **Populate Initial Data** (Optional)

   ```bash
   python populate_data.py
   ```

4. **Create Admin User**

   ```bash
   python create_superuser.py
   ```

   (Default: admin/admin)

5. **Run Server**

   ```bash
   python manage.py runserver
   ```

6. **Access**
   - Website: [http://localhost:8000](http://localhost:8000)
   - Admin Panel: [http://localhost:8000/admin](http://localhost:8000/admin)

## Project Structure

- `portfolio_project/`: Project configuration.
- `portfolio/`: Main app containing models, views, and templates.
- `templates/`: HTML templates.
- `static/`: Static files (CSS, JS, Images).
- `media/`: User-uploaded content (Project images).
