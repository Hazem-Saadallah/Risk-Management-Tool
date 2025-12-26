#!/bin/bash

rm -fr ./migrations ./instance

# Create Initial Migration
flask --app main db init

# Apply Migrations
flask --app main db migrate -m "Initial migration"

# Seed Database with Sample Data
flask --app main db upgrade

# Run the Application
python database/Seeder/seed_data.py




# The application will be available at `http://localhost:5000`

## Default Login Credentials
# Username: `admin`
# Password: `admin123`

python main.py
