import os, csv

class Attendee:
    total_registered = 0
    
    def __init__(self, name, email, phone, ticket_type):
        self.name, self.email = name, email
        self.phone, self.ticket_type = phone, ticket_type
        Attendee.total_registered += 1

    def __str__(self):
        return f"{self.name} ({self.email}) -{self.ticket_type}"

    def to_dict(self):
        return vars(self)


class Session:

    def __init__(self, title, speaker, capacity):
        self.title, self.speaker, self.capacity = title, speaker, capacity
        self.attendees = []

    def __str__(self):
        return f"{self.title} by {self.speaker} - {len(self.attendees)}/{self.capacity} seats taken"

    def available_seats(self):
        return f"{self.capacity - len(self.attendees)} seats left"
    
    def is_full(self):
        return len(self.attendees) == self.capacity

    def add_attendee(self, attendee):
        if not self.is_full():
            if attendee.email not in self.attendees:
                self.attendees.append(attendee.email)
                return f"{attendee.name} was added succesfully"
            else:
                print(f"{attendee} is already registered for {self.title}")
                return False
        else:
            print(f"{self.title} has reached maximum capacity")
            return False

    def remove_attendee(email):
        if email in self.attendees:
            [eml for eml in self.attendees if eml != email]
            return True
        else:
            print(f"{email} not found")
            return False


### Recursive input function with dynamic numeric validator
def collect_input(prompt, numeric=False):
    entry = input(f"{prompt}: ").strip()
    while numeric:
        return int(entry) if entry.isdigit() else collect_input(prompt, True)
    return entry

### Formats all Headers
def pretty_header(title, length):
    return f"\n{length*"-"} {title} {length*"-"}"



### Saves registered attendees To CSV
def save_attendees(attendees, filename='attendees.csv'):
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=['Email', 'Name', 'Phone', 'Ticket'])
        writer.writeheader()
        rows = [{"Email": email, "Name": attendee.name, 
                 "Phone": attendee.phone, "Ticket": attendee.ticket_type} for email, attendee in attendees.items()]
        writer.writerows(rows)

### Loads saved attendees from csv
def load_attendees(filename='attendees.csv'):
    saved_attendees = {}
    try:
        with open(filename, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                email, name, phone, ticket = row['Email'], row['Name'], row['Phone'], row['Ticket']
                saved_attendees[email] = Attendee(name, email, phone, ticket)
    except FileNotFoundError():
        return {}
    else:
        return saved_attendees
    finally:
        print(f"Successfully loaded attendees!")



### Saves all registered user sessions to csv
def save_sessions(title, email, filename='user_sessions.csv'):
    if not os.path.exists(filename):
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=['Session', 'Email'])
            writer.writeheader()
            writer.writerow({'Session': title, 'Email': email})
    else:
        with open(filename, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=['Session', 'Email'])
            writer.writerow({'Session': title, 'Email': email})

### Loads saved user sessions
def load_sessions(filename='user_sessions.csv'):
    if os.path.exists(filename):
        try:
            with open(filename, encoding='utf-8') as file:
                reader = csv.DictReader(file, fieldnames=['Session', 'Email'])
                emails, saved_sessions = [], []
                for row in reader:
                    emails.append(row['Email'])
                    saved_sessions.append(row['Session'])
            
                for title in set(saved_sessions[1:]):
                    indices = [ind for ind, session in enumerate(saved_sessions) if title == session]
                    sessions[title].attendees = [emails[i] for i in indices]
        except Exception as e:
            print(f"⚠️ Error occured: {e}")




### This Recursive function registers a new attendee after verifying user email doesn't exist
def register_attendees():
    print(pretty_header("😎 Register Attendee",7))
    email = collect_input("Enter your email")
    if email not in attendees.keys():
        name, phone, ticket_type = [collect_input(f"Enter {field}", val) for field, val in [('name', 0), ('phone', True), ('ticket_type',0)]]
        attendees[email] = Attendee(name, email, phone, ticket_type)
        save_attendees(attendees)
        print(f"✅ Success: {name} is now registered")
    else: 
        print(f"ℹ️  {email} already exist")
    more_input = collect_input("\nRegister another attendee? (Type 'y' to proceed or anything else to cancel)")
    return register_attendees() if more_input.lower() == "y" else start_program()



### This Recursive function registers a user for a session after verifying user is registered
def sign_up_for_session():
    print(pretty_header("➕ Sign up for a Session",7))
    available_sessions = {num : title for num, title in enumerate(sessions.keys(),1)}

    print(f"\nAvailable Sessions\n{'-'*19}")
    print(f"{"\n".join(f"{ind} -> {title}" for ind, title in available_sessions.items())} ")

    entry = collect_input(f"\nSelect a session: (Enter session number)", True)

    if entry in range(1, len(available_sessions)+1):
        session_title = available_sessions.get(entry)
        print(pretty_header(f"Sign up for {session_title}",2))
        email = collect_input("Enter your registered email")

        if email in attendees.keys() and email not in sessions[session_title].attendees:
            save_sessions(session_title, email)
            sessions[session_title].add_attendee(attendees[email])
            print(f"✅ Success: {attendees[email].name} signed up for {session_title} ")
        elif email in sessions[session_title].attendees:
            print(f"ℹ️  {attendees[email].name} already signed up for {session_title}")
        else:
            print(f"ℹ️  Error: {email} not found")
    else: 
        print(f"Error: No session corresponds for your entry {entry}")
    more_input = collect_input("\nSign up for another session? (Type 'y' to proceed or anything else to cancel)")
    return sign_up_for_session() if more_input.lower() == "y" else start_program()



### This Recursive function finds a registered user by name or email
def search_attendee():
    print(pretty_header("🔎 Search for an Attendee",7))
    attendee_name = [obj.name.lower() for obj in attendees.values()]

    name_email = collect_input("Enter name or email")
    if name_email in attendees.keys():
        print(attendees.get(name_email).to_dict())
    elif any(name_email.lower() in name for name in attendee_name): 
        matched = [obj.to_dict() for obj in attendees.values() if name_email.casefold() in obj.name.casefold()]
        print(f"{pretty_header(f"-> Found {len(matched)} record(s) <-",5)}")
        for match in matched: print(match)
    else:
        print(f"ℹ️  user {name_email} not found")
    more_input = collect_input("\nSearch another attendee? (Type 'y' to proceed or anything else to cancel)")
    return search_attendee() if more_input.lower() == "y" else start_program()



### This Recursive function shows all sessions a registered user signed up for, verifies user is registered
def find_attendee_sessions():
    print(pretty_header("👀 Find Attendee Sessions",7))
    
    email = collect_input("Enter attendee email")
    if email in attendees.keys():
        print([session for session, obj in sessions.items() if email in obj.attendees])
    else:
        print(f"ℹ️  {email} not found")
    more_input = collect_input("\nFind sessions for another attendee? (Type 'y' to proceed or anything else to cancel)")
    return find_attendee_sessions() if more_input.lower() == "y" else start_program()



### This function displays a comprehensive summary of all registered users and sessions
def event_summary():
    print(pretty_header("ℹ️  All Upcoming Events",7))
    for session, obj in sessions.items():
        print(f"\n{f"Session:":<17} {session} \n{f"Speaker:":<17} {obj.speaker}")
        print(f"{f"Enrolment:":<17} {"FULL" if obj.is_full() else f"{len(obj.attendees)} / {(obj.capacity)}"}")
        print(f"{f"Total registered:":<17} {len(obj.attendees)} \n<-{30*'-'}->")
        registered_vip = [obj for obj in attendees.values() if obj.ticket_type.lower() == "vip"]
    print(f"\nTotal Registered Attendees: {Attendee.total_registered}")
    print(f"Total VIP Registered: {len(registered_vip)}")

    more_input = collect_input("\nReturn to main menu? (Type 'y' to proceed or anything else to cancel)")
    return start_program() if more_input.lower() == "y" else exit()



def menu_action(func):
    return func()

def start_program():
    menu_item = {'Register Attendee': register_attendees, 
                    'Sign up for Session': sign_up_for_session, 
                    'Search Attendee': search_attendee,
                    'Find Attendee Sessions': find_attendee_sessions, 
                    'View Event Summary': event_summary}
    menu_list = [label for label in menu_item.keys()]
    load_sessions()

    print(f"\n💁🏽‍♀️  Welcome To Lagos Event Tech Fair 2026 \n{'-'*44}")
    for index, key in enumerate(menu_list):
        print(f"Enter '{index}' -> {key}")
    print("\nOR Enter ANY other number to cancel")
    print("➡️  (Accepts only numbers)")

    
    user_selects = collect_input("\nSelect an action", True)
    if user_selects in range(len(menu_list)):
        return menu_action(menu_item.get(menu_list[user_selects])) 
    else: 
        exit()



if __name__ == "__main__":
    all_sessions = [Session('Data Science', 'Ayyub', 5), Session('Intro to AI', 'Peter B', 10)]
    attendees = load_attendees() if os.path.exists("attendees.csv") else {}
    sessions = {session.title:session for session in all_sessions}

    print(start_program())
