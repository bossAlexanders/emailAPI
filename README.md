# User Manager Application (Tkinter + ReqRes API)

## Overview
User Manager Application is a simple desktop GUI application built with Python and Tkinter. It fetches user data from the public ReqRes API, displays it in a list, allows filtering by name, and enables sending emails to selected users via the default email client.

## Features
- Fetches user data from the ReqRes public API  
- Displays users in a list  
- Filters users by first or last name (case-insensitive)  
- Opens the default email client to send an email to a selected user  
- Simple and responsive Tkinter-based GUI  

## API Used
ReqRes API  
Endpoint:  
https://reqres.in/api/users?page=1&per_page=12  

Fetched fields:
- id  
- email  
- first_name  
- last_name  
- avatar  

## Application Workflow
1. Fetch users from the ReqRes API on startup  
2. Display all users in the Listbox  
3. Enter text in the search field and click **Search**  
4. Filter users by first name or last name  
5. Select a user from the list  
6. Click **Send Email** to open the default email client
