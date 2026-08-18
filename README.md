# API Information Fetcher

## Project Name

API Information Fetcher

## Purpose

This project fetches user information from a public API using Python and displays useful information in the terminal.

## How It Works

```text
Python
   ↓
API Request
   ↓
API
   ↓
Server
   ↓
Response
   ↓
JSON
   ↓
Python Dictionary
   ↓
Useful Information
   ↓
Terminal Output

The program sends a GET request to the API using Python.

It checks the response status code.

If the status code is 200, the JSON response is converted into Python data.

Then important information such as name, username, email, phone, city, and website is extracted and displayed in the terminal.

The program also includes basic error handling for request or connection problems.

API Used

JSONPlaceholder API

API Endpoint:

https://jsonplaceholder.typicode.com/users/1

Python Libraries
requests

Install the library using


pip install requests

==============================
     API INFORMATION
==============================

Status: Success
Name: Leanne Graham
Username: Bret
Email: Sincere@april.biz
Phone: 1-770-736-8031 x56442
City: Gwenborough
Website: hildegard.org

==============================

What I Learned
What an API is
How Python communicates with an API
How to send a GET request
How to receive an API response
How to check HTTP status codes
How to convert JSON into Python data
How to extract important information
How to access nested data
How to handle basic API request errors
How to display API data in the terminal

author
simrah113