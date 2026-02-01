# User Configuration Manager

A simple Python utility to manage user settings such as adding, updating, deleting, and viewing configuration values using a dictionary.

Main file: user_configuration_manager.py

---

## Features

- Add a new setting  
- Update an existing setting  
- Delete a setting  
- View all current settings  
- Case-insensitive keys and values  

---

## Project Structure

user_configuration_manager.py  
README.md  

---

## How It Works

The script stores user settings in a Python dictionary and provides the following functions.

add_setting(settings_dict, key_value_pairs)  
Adds a new setting if the key does not already exist.

update_setting(settings, key_value_pair)  
Updates the value of an existing setting.

delete_setting(settings, key)  
Deletes a setting.

view_settings(settings)  
Displays all stored settings.

All keys and values are automatically converted to lowercase to keep the data consistent.

---

## How to Run

Make sure Python 3 is installed and run:
```
python user_configuration_manager.py
```
---

## Example Usage

user_settings = {}

add_setting(user_settings, ("Theme", "Dark"))  
update_setting(user_settings, ("Theme", "Light"))  
delete_setting(user_settings, "Theme")  
print(view_settings(user_settings))


