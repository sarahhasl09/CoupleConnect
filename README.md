
# CoupleConnect - Flask Blog Application

A collaborative blogging platform built with Flask that enables couples to create and share blogs together. Users can create multiple blogs, invite partners to collaborate, and post content with image support.

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Application](#running-the-application)

## Features

- **User Authentication**: Secure registration and login system
- **Blog Management**: Create and manage multiple blogs
- **Collaboration**: Invite other users to join and collaborate on blogs
- **Blog Posts**: Create, edit, and share blog posts with images
- **User Dashboard**: View and manage all created and joined blogs
- **Image Upload**: Support for PNG, JPG, JPEG, and GIF formats
- **Account Management**: Update user profile and account settings

## Prerequisites

Before setting up the project, ensure you have:

- **Python 3.8 or higher** - Download from [python.org](https://www.python.org)
- **pip** - Python package manager (usually comes with Python)


## Installation

Follow these steps to set up the CoupleConnect application:

### 1. Navigate to Project Directory

```bash
cd CoupleConnect/flask_blog
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize Database

```bash
flask db upgrade
```

If the migration folder is not present, you may need to initialize the migration folder first:

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

## Running the Application

### Start the Flask Development Server

```bash
flask run
```

The application will be available at: **http://127.0.0.1:5000**

### First Time Setup

1. Open the application in your browser
2. Register a new account
3. Create your first blog
4. Start creating blog posts!


## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'flask'`

**Solution:** Ensure your virtual environment is activated and all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: Database errors or migration issues

**Solution:** Rebuild the database:
```bash
rm flask_blog/static/site.db
flask db upgrade
```

### Issue: Port 5000 already in use

**Solution:** Specify a different port:
```bash
flask run --port 5001
```

### Issue: Images not uploading

**Solution:** Ensure the `static/uploads/` directory exists and has write permissions:
```bash
mkdir -p flask_blog/static/uploads
```
