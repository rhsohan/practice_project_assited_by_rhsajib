FROM python:3.11-slim

# Don’t write .pyc files and show logs directly
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set working directory inside container
WORKDIR /app

# Copy and install dependencies
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy all project files into container
COPY . /app/

# Run the Django server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

# .....................................................................................
# Summary

# 1. Go to project1/backend
# 2. pip freeze > requirements.txt
# 3. Create Dockerfile and .dockerignore
# 4. docker build -t my-django-app .
# 5. docker run -p 8000:8000 my-django-app
# 6. Open http://127.0.0.1:8000

# That’s all! Your Django project is now running inside Docker.

#.....................................................................................