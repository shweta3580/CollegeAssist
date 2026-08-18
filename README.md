# 🤖 CollegeAssist — Rule-Based College Information Chatbot

<p align="center">
  <b>A simple and interactive college information chatbot built for students.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/React-Frontend-61DAFB?style=for-the-badge&logo=react&logoColor=white" alt="React">
  <img src="https://img.shields.io/badge/Python-Backend-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-API-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/MySQL-Database-4479A1?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL">
</p>

---

## 📌 About The Project

**CollegeAssist** is a web-based **rule-based college information chatbot** designed to help students quickly find commonly required college information through a conversational interface.

Instead of searching through multiple sources, students can ask questions such as:

- "What courses are available?"
- "What are the fees?"
- "Tell me about the library."
- "Is hostel available?"
- "Does the college have transport?"

The chatbot identifies the user's intent using predefined **keywords and rules**, retrieves the relevant information from a **MySQL database**, and displays the response through a **React-based chat interface**.

> **Note:** CollegeAssist is a rule-based chatbot. It does not use a machine-learning model or generative AI API.

---
---




## ✨ Features

- 💬 Interactive chatbot interface
- 🎯 Rule-based intent detection
- 🗄️ MySQL database integration
- 🔌 Flask REST API
- ⚡ Fast response for predefined queries
- 📚 College information stored in database
- 🛡️ Fallback response for unsupported questions
- 🌐 React-based responsive interface
- 🧩 Simple and maintainable architecture

---

## 🧠 How It Works

The chatbot follows a simple request-response pipeline:

```text
              👨‍🎓 Student
                   │
                   ▼
        ┌────────────────────┐
        │   React Frontend   │
        │    Chat Interface  │
        └──────────┬─────────┘
                   │
                   │ HTTP POST
                   ▼
        ┌────────────────────┐
        │    Flask Backend   │
        │      /api/chat     │
        └──────────┬─────────┘
                   │
                   ▼
        ┌────────────────────┐
        │ Rule-Based Engine  │
        │ Intent Detection   │
        └──────────┬─────────┘
                   │
                   ▼
        ┌────────────────────┐
        │   MySQL Database   │
        │ Rules + Information│
        └──────────┬─────────┘
                   │
                   ▼
              🤖 Response
                   │
                   ▼
              👨‍🎓 Student
