# GitHub Username Availability Checker

Check the availability of GitHub usernames with this Python script.

## Table of Contents

- [Introduction](#introduction)
- [Features](#features)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)

## Introduction

The **GitHub Username Availability Checker** is a Python script that allows you to quickly check the availability of GitHub usernames. It automates the process of generating random usernames and checking their availability on GitHub.

## Features

- Check the availability of GitHub usernames in bulk.
- Automatically generate random usernames for checking.
- Save available usernames to a text file for future reference.

## Getting Started

Follow these instructions to get the project up and running on your local machine.

### Prerequisites

Make sure you have the following prerequisites installed:

- Python 3.x
- `requests` library
- `colorama` library

### Installation

1. Clone the repository to your local machine:
```bash
git clone https://github.com/yourusername/username-availability-checker.git
```
2. Change to the project directory:
```bash
cd username-availability-checker
```
3. Run The Script:
```bash
python checker.py
```
### Usage

Run the script as described in the installation section.
The script will generate random usernames and check their availability on GitHub.
Available usernames will be saved to a text file named available_usernames.txt.


### Check a specific username

You can check a single, specific username instead of running the random scanner:

```bash
python checker.py --username 96ibman
```

- If the username is taken, the script prints the GitHub profile link.  
- If the username is available, it prints "USERNAME AVAILABLE" and writes it to `available2usernames.txt`.  

### Contributing

We welcome contributions to improve this project. To contribute, please follow these steps:

- Fork the repository.
- Create a new branch for your feature or bug fix: git checkout
  -b feature/your-feature.
- Make your changes and commit them: git commit -m 'Add your feature'.
- Push to the branch: git push origin feature/your-feature.
- Create a pull request.
