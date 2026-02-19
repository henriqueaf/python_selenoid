# Selenium + Pytest + Selenoid Test Project

This project is intended to execute automated tests using Selenium and Python's pytest (test library) with Selenoid as the browser automation platform.

## Table of Contents

- [Technologies Used](#technologies-used)
- [Prerequisites](#prerequisites)
- [Setup and Execution](#setup-and-execution)
  - [1. Run tests automatically](#1-run-tests-automatically)
  - [2. Run tests manually](#2-run-tests-manually)
- [Project Structure](#project-structure)

## Technologies Used

- **Python 3.13.3** - Programming language
- **Selenium 4.40.0** - Web browser automation framework
- **pytest 9.0.2** - Testing framework
- **Selenoid** - Lightweight Selenium hub implementation
- **Docker** - Container platform for running Selenoid
- **Docker Compose** - Tool for defining multi-container Docker applications

## Prerequisites

Before starting, you need to have the following installed:

- **Docker** - Container platform
- **Docker Compose** - Tool for defining and running multi-container Docker applications

You also need to pull the required Docker images:

```sh
docker pull selenoid/chrome:latest
```

## Setup and Execution

### 1. Run tests automatically

```sh
docker compose run --rm python_selenium pytest
```

This will:
- **Run the tests** automatically using `pytest` command inside the container `python_selenium`.

### 2. Run tests manually

```sh
docker compose run --rm python_selenium /bin/ash
```

This will start:
- **Selenoid** on `http://localhost:4444`
- **Selenoid UI** on `http://localhost:8080` (for viewing browser sessions in real-time)

Now you can run:
- All the tests:
```sh
pytest
```

- Individual tests:
```sh
pytest test_google.py
```

## Project Structure

- [`tests`](tests) - Folder containing all the tests that will be executed by pytest library
- [`docker-compose.yml`](docker-compose.yml) - Docker Compose configuration
- [`selenoid/browsers.json`](selenoid/browsers.json) - Selenoid browser configuration
- [`requirements.txt`](requirements.txt) - Python dependencies
- [`pytest.ini`](pytest.ini) - Pytest configuration
