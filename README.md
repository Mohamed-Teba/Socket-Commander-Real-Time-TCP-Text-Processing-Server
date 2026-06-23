# 🔌 **SocketCommander — Real-Time TCP Text Processing Server**

**A Lightweight Multi-Threaded TCP Server for Instant Text Command Execution**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Socket](https://img.shields.io/badge/Socket-Programming-FF6B6B?style=for-the-badge)
![TCP](https://img.shields.io/badge/TCP-Protocol-4ECDC4?style=for-the-badge)
![MultiThreading](https://img.shields.io/badge/Multi--Threading-Enabled-45B7D1?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

---

### ⚡ **Real-Time** • **Multi-Client** • **Lightweight**

**Send, Process, and Receive** text transformations instantly over TCP sockets using simple command protocols. Built with Python's native `socket` and `threading` modules — zero external dependencies.

## 📋 **Project Overview**

This project implements a **concurrent TCP server** that accepts multiple client connections simultaneously and performs real-time text processing based on simple command protocols. Each client is handled in a separate thread, ensuring non-blocking operations and smooth multi-user experience.

The server supports a variety of **text transformation commands**:

- **UPPER** — Convert text to uppercase
- **LOWER** — Convert text to lowercase
- **REVERSE** — Reverse the string
- **COUNT** — Count total characters
- **VOWELS** — Count vowels in the text
- **TIME** — Get current server time
- **DATE** — Get current server date

**Perfect for learning socket programming, building lightweight APIs, and understanding TCP communication fundamentals.**

## 🚀 **Key Features**

| Feature | Description | Icon |
|---------|-------------|------|
| **🔌 TCP Socket Server** | Native Python socket implementation | 🔗 |
| **🧵 Multi-Threading** | Handles multiple clients concurrently | 🧵 |
| **📝 Text Commands** | Simple `COMMAND:text` protocol | 📜 |
| **🔤 UPPER/LOWER** | Case transformation utilities | 🔡 |
| **🔄 REVERSE** | String reversal processing | 🔄 |
| **🔢 COUNT** | Character counting | 🔢 |
| **🅰️ VOWELS** | Vowel detection and counting | 🅰️ |
| **⏰ TIME** | Real-time server clock | ⏰ |
| **📅 DATE** | Current server date | 📅 |
| **📊 Logging** | Auto-generated server logs with timestamps | 📊 |
| **⚠️ Error Handling** | Graceful client disconnections | 🛡️ |

## 🛠️ **Tech Stack**

- **Core**: Python 3.x
- **Networking**: Native `socket` module (TCP/IP)
- **Concurrency**: Native `threading` module
- **Logging**: File-based with `datetime` timestamps
- **Protocol**: Custom text-based `COMMAND:payload` format

## 📁 **Project Structure**

```bash
socket-commander/
├── server.py          # Main TCP server (multi-threaded)
├── client.py          # Interactive TCP client
├── server_log.txt     # Auto-generated connection & command logs
├── LICENSE.txt        # MIT License
└── README.md          # This file
```

## 🖥️ **Installation & Quick Start**

### Prerequisites
- Python 3.6+
- No external dependencies required!

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/socket-commander.git
cd socket-commander
```

### 2. Start the Server
```bash
python server.py
```

You should see:
```
Server Running on Port 5000. Still Waiting For Clients ...
```

### 3. Connect with Client(s)
Open a new terminal and run:
```bash
python client.py
```

You can open **multiple terminals** to test multi-client support!

## 🎮 **How to Use**

### Client Commands
Once connected, type commands in the format:
```
COMMAND:your_text_here
```

### Available Commands

| Command | Example Input | Output |
|---------|---------------|--------|
| `UPPER` | `UPPER:hello world` | `HELLO WORLD` |
| `LOWER` | `LOWER:HELLO WORLD` | `hello world` |
| `REVERSE` | `REVERSE:hello` | `olleh` |
| `COUNT` | `COUNT:hello` | `5` |
| `VOWELS` | `VOWELS:hello world` | `3` |
| `TIME` | `TIME` | `14:30:45` |
| `DATE` | `DATE` | `2025-11-30` |
| `QUIT` | `QUIT` | Disconnects client |

### Example Session
```bash
Connected! Type Your Command (e.g. UPPER:hello)

 → UPPER:mohamed
Server →  MOHAMED

 → LOWER:MOHAMED
Server →  mohamed

 → REVERSE:hello
Server →  olleh

 → COUNT:programming
Server →  11

 → VOWELS:programming
Server →  3

 → TIME
Server →  19:31:11

 → DATE
Server →  2025-11-30

 → QUIT
Goodbye !
```

## 📊 **Server Logs**

All activities are automatically logged to `server_log.txt`:

```
2025-11-30 19:30:53 | Client1 Connected From 127.0.0.1:55801
2025-11-30 19:31:11 | Client1 → UPPER:mohamed
2025-11-30 19:31:11 | Sent to Client1 → MOHAMED
2025-11-30 19:31:19 | Client1 → LOWER:MOHAMED
2025-11-30 19:31:19 | Sent to Client1 → mohamed
2025-11-30 19:31:36 | Client1 DisConnected Unexpectedly
2025-11-30 19:31:40 | Client2 Connected From 127.0.0.1:55809
```

## 🔍 **TCP Communication Analysis**

The project includes Wireshark-compatible TCP flow analysis. The communication follows standard TCP handshake:

- **SYN** → Client initiates connection
- **SYN-ACK** → Server acknowledges
- **ACK** → Connection established
- **PSH, ACK** → Data transmission (commands & responses)
- **RST, ACK** → Connection reset on disconnect

![TCP Flow](wireshark.png)

## 📡 **Protocol Specification**

```
Format:  COMMAND:payload
Bytes:   UTF-8 encoded
Buffer:  1024 bytes
Port:    5000
Host:    127.0.0.1 (localhost)
```

## 🛡️ **Error Handling**

- **Invalid Format**: Returns `ERROR: Type Your Command (e.g. UPPER:hello)`
- **Unknown Command**: Returns `ERROR: Unknown Command`
- **Client Disconnect**: Gracefully logs and closes connection
- **Unexpected Disconnect**: Caught and logged automatically

## 🧠 **Concepts Covered**

- TCP/IP Socket Programming
- Client-Server Architecture
- Multi-Threaded Concurrent Connections
- Thread Safety (Locks for shared counters)
- Text Protocol Design
- Graceful Connection Handling
- File-Based Logging Systems
- Network Packet Analysis (Wireshark)

## 🤝 **Contributing**

We welcome contributions! Possible improvements:

- 🔐 Add authentication layer
- 📡 Support for UDP protocol
- 🗄️ Add persistent database logging
- 🌐 WebSocket adapter for browser clients
- 📊 Real-time dashboard for monitoring
- 🔧 Add more text processing commands (e.g., BASE64, HASH)
- 🧪 Unit tests with pytest
- 📦 Docker containerization

## 📜 **License**

This project is licensed under the **MIT License** — free to use for education, research, and commercial purposes.

```
MIT License
Copyright (c) 2025 Mohamed Teba
```

## 👤 **Author**

**Mohamed Teba**

---

⭐ **Star this repo if you found it helpful!**
