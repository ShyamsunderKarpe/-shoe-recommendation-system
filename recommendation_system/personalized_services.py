# personalized_services.py
# This file contains personalized service logic for shoe recommendations

def suggest_shoe_replacement(user_data):
    """
    Suggest replacement for shoes based on usage count or age.
    """
    # Example condition: if a shoe is worn over 200 times, suggest replacement
    for shoe in user_data:
        if shoe['wear_count'] > 200:
            print(f"Suggest replacing shoe: {shoe['model']}")

def notify_shoe_care(user_data):
    """
    Notify user for shoe care based on time since last care.
    """
    for shoe in user_data:
        if shoe['days_since_last_care'] > 30:
            print(f"Time to care for: {shoe['model']}")
