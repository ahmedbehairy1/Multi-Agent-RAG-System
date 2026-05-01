def check_table_availability(date, time, branch):
    return f"Tables are available at {branch} on {date} at {time}."

def book_table(name, date, time, branch):
    return f"Table booked for {name} at {branch} on {date} at {time}."

def get_today_special(branch):
    return f"Today's special at {branch} is Grilled Chicken Meal."

def check_loyalty_points(user_id):
    return f"User {user_id} has 1200 loyalty points."