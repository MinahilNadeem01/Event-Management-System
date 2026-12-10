class Event:
    def __init__(self, event_id, name, date, venue, description):
        self.event_id = event_id
        self.name = name
        self.date = date
        self.venue = venue
        self.description = description

    def display_details(self):
        return {
            "Event ID": self.event_id,
            "Event Name": self.name,
            "Date": self.date,
            "Venue": self.venue,
            "Description": self.description
        }


class Participant:
    def __init__(self, participant_id, name, email, event_id):
        self.participant_id = participant_id
        self.name = name
        self.email = email
        self.event_id = event_id

    def display_details(self):
        return {
            "Participant ID": self.participant_id,
            "Name": self.name,
            "Email": self.email,
            "Event ID": self.event_id
        }

