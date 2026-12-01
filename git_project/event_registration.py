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
                return True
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


def collect_input(prompt, numeric=False):
    entry = input(f"{prompt}: ")
    while numeric:
        return int(entry) if entry.isdigit() else collect_input(prompt, True)
    return entry


def register_attendees():
    print(f"\n{7*"-"} Register Attendee {7*"-"}")
    email = collect_input("enter email")
    if email not in attendees.keys():
        name, phone, ticket_type = [collect_input(f"enter {field}", val) for field, val in [('name', 0), ('phone', True), ('ticket_type',0)]]
        attendees[email] = Attendee(name, email, phone, ticket_type)
        print(f"Success: {name} is now registered")
    else: 
        print(f"{email} already exist")
        more_input = collect_input("\nRegister another attendee? (Type 'y' to proceed or 'n' to cancel)")
        return register_attendees() if more_input.lower() == "y" else menu()


def sign_up_for_session():
    print(f"\n{7*"-"} Sign up for a Session {7*"-"}")

    session_title = collect_input("enter session title")
    if session_title in sessions.keys():
        email = collect_input("enter attendee email")
        if email in attendees.keys():
            sessions[session_title].add_attendee(attendees[email])
            print(f"Success: {attendees[email].name} signed up for {session_title} ")
        else:
            print(f"Error: {email} not found")
    else: 
        print(f" Error: No {session_title} session exist")
    more_input = collect_input("\nSign up for another session? (Type 'y' to proceed or 'n' to cancel)")
    return sign_up_for_session() if more_input.lower() == "y" else menu()


def search_attendee():
    name_email = collect_input("enter attendee name or email")
    if name_email in attendees.keys():
        print(f"{attendees[name_email].to_dict()}")
    elif name_email in [obj.name for obj in attendees.values()]:
        for obj in attendees.values():
            if obj.name == name_email:
                print(f"{obj.to_dict()}")
    else:
        print(f"{name_email} not found")
    more_input = collect_input("\nSearch another attendee? (Type 'y' to proceed or 'n' to cancel)")
    return search_attendee() if more_input.lower() == "y" else menu()



def find_attendee_sessions():
    print(f"\n{7*"-"} Find Attendee Sessions {7*"-"}")
    
    email = collect_input("enter attendee email")
    if email in attendees.keys():
        print([session for session, obj in sessions.items() if email in obj.attendees])
    else:
        print(f"{email} not found")
    more_input = collect_input("\nFind sessions for another attendee? (Type 'y' to proceed or 'n' to cancel)")
    return find_attendee_sessions() if more_input.lower() == "y" else menu()

def event_summary():
    print(f"\n{7*"-"} All Events Summary {7*"-"}")
    for session, obj in sessions.items():
        print(f"session: {session} \ntitle: {obj.title} \nspeaker: {obj.speaker}")
        print(f"enrolment: {"FULL" if obj.is_full() else str(len(obj.attendees))+"/"+str(obj.capacity)}")
        print(f"total registered for {session}: {len(obj.attendees)}")
        registered_vip = [email for email in obj.attendees if attendees[email].ticket_type.lower() == "vip"]
    print(f"Total Registered Attendees: {Attendee.total_registered}")
    print(f"Total VIP Registered: {len(registered_vip)}")
    

def menu():
    while True:
        menu = ['Register Attendee', 'Sign up for Session', 'Search Attendee', 'Find Attendee Sessions', 'Event Summary']

        print(f"\nWelcome To Lagos Event Tech Fair 2026")
        for index, item in enumerate(menu):
            print(f"Enter '{index}' to {item}")
        print("Enter any other key to cancel")

        user_selects = collect_input("\nEnter a number", True)

        if user_selects == 0:
            register_attendees()
        elif user_selects == 1:
            sign_up_for_session()
        elif user_selects == 2:
            search_attendee()
        elif user_selects == 3:
            find_attendee_sessions()
        elif user_selects == 4:
            event_summary()
        else:
            exit()



if __name__ == "__main__":
    all_sessions = [Session('Data Science', 'Ayyub', 25), Session('Intro to AI', 'Peter B', 30)]
    attendees = {}
    sessions = {session.title:session for session in all_sessions}

    menu()


