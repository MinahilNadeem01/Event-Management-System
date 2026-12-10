
import streamlit as st

from event_management import Event, Participant
from file_handler import (
    load_events,
    save_events,
    load_participants,
    save_participants
)

# Page configuration
st.set_page_config(
    page_title="Event Management System",
    page_icon="🎉",
    layout="wide"
)

st.title("🎉 Event Management System")
st.write("Manage your events and participants in one place.")

# Sidebar menu
menu = st.sidebar.selectbox(
    "Select an Option",
    [
        "Dashboard",
        "Add Event",
        "View Events",
        "Register Participant",
        "View Participants"
    ]
)

# Dashboard
if menu == "Dashboard":
    events = load_events()
    participants = load_participants()

    col1, col2 = st.columns(2)

    col1.metric("Total Events", len(events))
    col2.metric("Total Participants", len(participants))

    st.subheader("Welcome!")
    st.write("Use the sidebar to manage events and participants.")

# Add Event
elif menu == "Add Event":
    st.header("Add New Event")

    with st.form("event_form"):
        name = st.text_input("Event Name")
        date = st.date_input("Event Date")
        venue = st.text_input("Event Venue")
        description = st.text_area("Event Description")

        submit = st.form_submit_button("Add Event")

        if submit:
            if name and venue:
                events = load_events()

                event = Event(
                    len(events) + 1,
                    name,
                    str(date),
                    venue,
                    description
                )

                events.append(event.display_details())
                save_events(events)

                st.success("Event added successfully!")
            else:
                st.error("Please enter event name and venue.")

# View Events
elif menu == "View Events":
    st.header("All Events")

    events = load_events()

    if events:
        for event in events:
            st.subheader(event["Event Name"])
            st.write("Date:", event["Date"])
            st.write("Venue:", event["Venue"])
            st.write("Description:", event["Description"])
            st.divider()
    else:
        st.info("No events available yet.")

# Register Participant
elif menu == "Register Participant":
    st.header("Register New Participant")

    events = load_events()

    if events:
        with st.form("participant_form"):
            name = st.text_input("Participant Name")
            email = st.text_input("Email Address")

            event_names = [event["Event Name"] for event in events]
            selected_event = st.selectbox("Select Event", event_names)

            submit = st.form_submit_button("Register")

            if submit:
                if name and email:
                    participants = load_participants()

                    selected = next(
                        event for event in events
                        if event["Event Name"] == selected_event
                    )

                    participant = Participant(
                        len(participants) + 1,
                        name,
                        email,
                        selected["Event ID"]
                    )

                    participants.append(participant.display_details())
                    save_participants(participants)

                    st.success("Participant registered successfully!")
                else:
                    st.error("Please enter name and email.")
    else:
        st.warning("Please add an event before registering participants.")

# View Participants
elif menu == "View Participants":
    st.header("Registered Participants")

    participants = load_participants()

    if participants:
        for participant in participants:
            st.write("Name:", participant["Name"])
            st.write("Email:", participant["Email"])
            st.write("Event ID:", participant["Event ID"])
            st.divider()
    else:
        st.info("No participants registered yet.")
