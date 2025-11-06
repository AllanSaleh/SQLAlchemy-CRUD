# Lesson 7: CRUD Operations with SQLAlchemy - In-Class Assignments

## Overview
These assignments are designed to be completed during the lesson as you follow along with the instructor. Each assignment corresponds to a specific part of the lesson and builds upon the previous concepts.

## Setup Instructions
1. Make sure you have the required dependencies installed:
   ```bash
   pip install SQLAlchemy==2.0.23
   ```

2. Create a new Python file called `inclass_practice.py` in your working directory

3. Copy the model definitions from the lesson materials into your file

## Assignment Structure
- **Assignment 1**: Building Tables with Relationships - Part 1 Recap
- **Assignment 2**: Basic CRUD Operations - Part 2 Practice
- **Assignment 3**: Advanced CRUD with Relationships - Part 3 Practice

---

## Assignment 1: Building Tables with Relationships

### Learning Objectives
- Set up declarative mapping with relationships
- Create one-to-many and many-to-many relationships
- Understand relationship configurations

### Tasks

#### Task 1.1: Set Up Basic Models
Create the User and Post models with one-to-many relationship:

```python
from sqlalchemy import create_engine, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, sessionmaker, Mapped, mapped_column, declarative_base

Base = declarative_base()

# TODO: Create User model with posts relationship
class User(Base):
    __tablename__ = 'users'
    
    # Your code here:

# TODO: Create Post model with author relationship
class Post(Base):
    __tablename__ = 'posts'
    
    # Your code here:

# TODO: Set up database and session
# Your code here:
```

**Expected Output:**
```
Database tables created successfully
Session ready for use
```

---