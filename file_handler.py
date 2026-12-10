
import json
from pathlib import Path

# Project ke data folder ka path
DATA_FOLDER = Path(__file__).parent / "data"

EVENTS_FILE = DATA_FOLDER / "events.json"
PARTICIPANTS_FILE = DATA_FOLDER / "participants.json"


# JSON file se data read karna
def load_data(file_path):
    with open(file_path, "r") as file:
        return json.load(file)


# JSON file mein data save karna
def save_data(file_path, data):
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


# Events ka data
def load_events():
    return load_data(EVENTS_FILE)


def save_events(events):
    save_data(EVENTS_FILE, events)


# Participants ka data
def load_participants():
    return load_data(PARTICIPANTS_FILE)


def save_participants(participants):
    save_data(PARTICIPANTS_FILE, participants)
