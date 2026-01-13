import tkinter as tk
import requests
import webbrowser
from typing import List, Dict, Optional


def fetch_users() -> List[Dict[str, str]]:
    """
    Fetches a list of users from the ReqRes API.
    
    Returns:
        A list of dictionaries containing user data (id, email, first_name, last_name, avatar).
        Returns an empty list if the request fails.
    """
    url = 'https://reqres.in/api/users?page=1&per_page=12'
    response = requests.get(url)
    
    if response.status_code == 200:
        users_data = response.json()
        return users_data['data']
    else:
        print(f'Error: {response.status_code}')
        return []


def display_users(users: List[Dict[str, str]]) -> None:
    """
    Displays users in the Listbox widget.
    
    Args:
        users: List of user dictionaries to display.
    """
    user_listbox.delete(0, tk.END)
    
    for user in users:
        user_info = (f"Name: {user['first_name']} {user['last_name']} | "
                     f"Email: {user['email']}")
        user_listbox.insert(tk.END, user_info)


def filter_users() -> None:
    """
    Filters users based on search text input.
    
    Searches in both first name and last name fields (case-insensitive).
    """
    filter_text = entry_filter.get().lower()
    filtered_users = [
        user for user in all_users
        if (filter_text in user['first_name'].lower() or 
            filter_text in user['last_name'].lower())
    ]
    display_users(filtered_users)


def send_email() -> None:
    """
    Opens default email client to send email to selected user.
    
    Extracts email from the selected Listbox item and creates a mailto link.
    """
    selected_index = user_listbox.curselection()
    
    if not selected_index:
        print("No user selected")
        return
    
    selected_user_info = user_listbox.get(selected_index)
    email = selected_user_info.split('Email: ')[-1]
    mailto_link = f'mailto:{email}'
    webbrowser.open(mailto_link)


def create_gui() -> None:
    """
    Creates and configures the main GUI window for the user manager application.
    
    The GUI includes:
    - Search field for filtering users
    - Listbox to display users
    - Button to email selected user
    """
    global root, entry_filter, user_listbox, all_users
    
    root = tk.Tk()
    root.title("User Manager Application")
    
    # Fetch initial user data
    all_users = fetch_users()
    
    # Create and place widgets
    label_search = tk.Label(root, text="Search:")
    label_search.grid(row=0, column=0, pady=10, padx=10)
    
    entry_filter = tk.Entry(root, width=30)
    entry_filter.grid(row=0, column=1, pady=10, padx=10)
    
    button_filter = tk.Button(root, text="Search", command=filter_users)
    button_filter.grid(row=0, column=2, pady=10, padx=10)
    
    user_listbox = tk.Listbox(root, width=70, height=15)
    user_listbox.grid(row=1, column=0, columnspan=3, 
                      sticky="nsew", pady=10, padx=10)
    
    button_send_email = tk.Button(root, text="Send Email", 
                                  command=send_email, width=20)
    button_send_email.grid(row=2, column=0, columnspan=3, 
                           sticky="we", pady=10, padx=10)
    
    # Configure grid weights for resizing
    root.grid_rowconfigure(1, weight=1)
    root.grid_columnconfigure(1, weight=1)
    
    # Display initial users
    display_users(all_users)
    
    # Run the application
    root.mainloop()


if __name__ == "__main__":
    """
    User Manager Application
    
    This application allows users to:
    1. View a list of users fetched from the ReqRes API
    2. Search/filter users by name
    3. Send emails to selected users directly from the application
    
    The application uses Tkinter for the GUI and requests for API communication.
    """
    create_gui()