# NEXUS TUI

### Developer Command Center

**A real-time terminal dashboard for monitoring your development environment.**

NEXUS TUI is a lightweight, modular developer command center built with Python and Textual. It brings essential development environment metrics into one terminal interface — system resources, Docker containers, and Git repository activity.

The goal is simple: give developers a single place to observe the state of their local development environment without switching between multiple tools.

---

## Overview

NEXUS TUI currently provides three independent monitoring modules:

| Module | Description                                     | Refresh   |
| ------ | ----------------------------------------------- | --------- |
| SYSTEM | CPU, RAM, disk and network monitoring           | 1 second  |
| DOCKER | Container status and Docker Engine connectivity | 5 seconds |
| GIT    | Repository state, branch and commit information | 3 seconds |

Each module operates through a dedicated collector, keeping data acquisition separate from the user interface.

## Features

### 🖥️ System Monitor

Real-time system resource monitoring powered by `psutil`.

- CPU utilization
- RAM usage and total memory
- Disk utilization
- Network download speed
- Network upload speed

### 🐳 Docker Monitor

Live Docker environment monitoring using the official Docker Python SDK.

- Docker Engine connectivity detection
- Total container count
- Running container count
- Stopped container count
- Container names and IDs
- Container image information
- Automatic reconnection when Docker Engine becomes available

Docker integration is currently read-only. NEXUS does not start, stop, restart, or remove containers.

### 🌿 Git Monitor

Repository monitoring powered by Git CLI.

- Repository name
- Current branch
- Clean / dirty working tree status
- Staged file count
- Modified file count
- Untracked file count
- Latest commit information

---

## Architecture

NEXUS follows a modular architecture based on separation of responsibilities.

```text
NEXUS TUI
│
├── main.py
│
├── nexus/
│   │
│   ├── core/
│   │   └── Application core
│   │
│   ├── collectors/
│   │   ├── system_collector.py
│   │   ├── docker_collector.py
│   │   └── git_collector.py
│   │
│   ├── services/
│   │
│   ├── models/
│   │
│   ├── ui/
│   │   └── dashboard.py
│   │
│   └── storage/
│
├── tests/
│
├── requirements.txt
└── README.md
```

### Design principles

**Separation of concerns**

Each collector is responsible for retrieving data from a specific source. The dashboard handles presentation.

**Modularity**

Monitoring modules are independent and can be extended without rewriting the entire application.

**Non-blocking I/O**

Docker and Git collection operations run in background workers to avoid blocking the Textual UI event loop.

**Read-only monitoring**

The current implementation focuses on observing the development environment rather than modifying it.

---

## Tech Stack

| Technology            | Purpose                    |
| --------------------- | -------------------------- |
| Python 3.13+          | Core programming language  |
| Textual               | Terminal User Interface    |
| psutil                | System resource monitoring |
| Docker SDK for Python | Docker Engine integration  |
| Git CLI               | Repository inspection      |
| subprocess            | External command execution |

---

## Requirements

Before running NEXUS, make sure you have:

- Python 3.13 or newer
- Git installed and available in PATH
- Docker Desktop (optional, required for Docker monitoring)
- Docker Engine running for live container information

NEXUS can run without Docker Engine. The Docker panel will report its connection status.

---

## Installation

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd DIRAC_VOID
```

Replace `<YOUR_REPOSITORY_URL>` with the actual repository URL.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows / Git Bash:**

```bash
source .venv/Scripts/activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Start NEXUS

Run the application from the project root:

```bash
python main.py
```

---

## Current Status

| Component                  | Status      |
| -------------------------- | ----------- |
| Project structure          | Implemented |
| Textual dashboard          | Implemented |
| System Monitor             | Implemented |
| Docker Monitor             | Implemented |
| Git Monitor                | Implemented |
| Background workers         | Implemented |
| Automated test suite       | Planned     |
| Responsive terminal layout | Planned     |
| Persistent configuration   | Planned     |

---

## Roadmap

NEXUS is under active development.

Planned improvements include:

- [ ] Improved terminal responsiveness and adaptive layouts
- [ ] Docker container resource monitoring (CPU and memory)
- [ ] Detailed container inspection
- [ ] Multiple Git repository support
- [ ] Git branch and commit history visualization
- [ ] Centralized configuration management
- [ ] Persistent application settings
- [ ] Logging and diagnostics
- [ ] Automated unit and integration tests
- [ ] Keyboard-driven navigation
- [ ] Extended developer environment monitoring

The roadmap may evolve as the architecture develops.

---

## Project Philosophy

NEXUS is being developed around a few core principles:

- **Visibility over complexity** — essential information should be immediately accessible.
- **Modularity over monolithic design** — independent components should remain independent.
- **Real data over mock data** — monitoring should reflect the actual state of the environment.
- **Non-invasive operation** — monitoring should not interfere with development workflows.
- **Extensibility** — new monitoring capabilities should be easy to integrate.

---

## License

No license has been specified yet. All rights are currently reserved by the project owner unless a license is added to the repository.

---

**NEXUS TUI — One terminal. Your entire development environment.**
