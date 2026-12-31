# ConnectChat – Real-Time Chat Application

## Project Overview

ConnectChat is a real-time messaging application developed using Python. It allows multiple users to connect through a server and exchange messages instantly.

This project demonstrates client-server communication using Python socket programming and multithreading.

## Features

- Real-time messaging between connected users.
- Multiple client connections.
- User name identification.
- Timestamp displayed with messages.
- Join and leave notifications.
- Two-way communication.
- Graceful client disconnection.
- Runs locally using localhost.

## Technologies Used

- Python
- Socket Programming
- Threading
- DateTime

## Project Structure

```text
Python-Task5-ChatApplication/
│
├── server.py
├── client.py
├── README.md
└── screenshots/
```

## How to Run the Project

### Step 1: Start the Server

Open the VS Code terminal and run:

```bash
py server.py
```

The server will start listening for client connections.

### Step 2: Start the First Client

Open another terminal and run:

```bash
py client.py
```

Enter your username when prompted.

### Step 3: Connect Another Client

Open an additional terminal and run:

```bash
py client.py
```

Enter another username.

### Step 4: Exchange Messages

Both users can now send and receive messages in real time.

Type `/quit` to leave the chat.

## Learning Outcomes

- Understanding client-server architecture.
- Learning Python socket programming.
- Using threads for simultaneous communication.
- Handling client connections and disconnections.
- Building a real-time messaging application.

## Developed By

**Mounika Gundala**

Python Programming Internship – Oasis Infobyte

**Project:** Task 5 – Chat Application
