def add_setting(settings_dict, key_value_pairs):
    key, value = key_value_pairs
    key = key.lower()
    value = value.lower()

    if key in settings_dict.keys():
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    settings_dict[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings, key_value_pair):
    key, value = key_value_pair
    key = key.lower()
    value = value.lower()

    if key in settings.keys():
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    
    return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings, key):
    key = key.lower()
    if key in settings.keys():
        del settings[key]
        return f"Setting '{key}' deleted successfully!"
    
    return "Setting not found!"

def view_settings(settings):
    if len(settings) == 0:
        return "No settings available."
    current_user_settings = ""
    
    for key,value in settings.items():
        current_user_settings += f"{key.capitalize()}: {value}\n"
    
    return f"Current User Settings:\n{current_user_settings}"



def main():
    user_settings = {}

    print(add_setting(user_settings, ("Theme", "Dark")))
    print(add_setting(user_settings, ("FontSize", "14")))
    print(view_settings(user_settings))

    print(update_setting(user_settings, ("Theme", "Light")))
    print(view_settings(user_settings))

    print(delete_setting(user_settings, "FontSize"))
    print(view_settings(user_settings))

if __name__ == "__main__":
    main()