class Hotel:
    def __init__(self, name, rooms):
        self.name = name
        self.rooms = rooms
        self.guests = []

    def book_room(self, guest_name, room_number):
        if room_number in self.rooms:
            if self.rooms[room_number] == False:
                self.rooms[room_number] = True
                self.guests.append(guest_name)
                print(f"Room {room_number} booked for {guest_name}")
            else:
                print(f"Room {room_number} is already booked")
        else:
            print(f"Room {room_number} does not exist")

    def check_out(self, guest_name):
        if guest_name in self.guests:
            self.guests.remove(guest_name)
            for room_number, booked in self.rooms.items():
                if booked:
                    self.rooms[room_number] = False
                    break
            print(f"{guest_name} checked out")
        else:
            print(f"{guest_name} is not in the hotel")

    def get_available_rooms(self):
        available_rooms = []
        for room_number, booked in self.rooms.items():
            if not booked:
                available_rooms.append(room_number)
        return available_rooms

    def get_booked_rooms(self):
        booked_rooms = []
        for room_number, booked in self.rooms.items():
            if booked:
                booked_rooms.append(room_number)
        return booked_rooms

class Guest:
    def __init__(self, name):
        self.name = name

class Room:
    def __init__(self, number):
        self.number = number

hotel = Hotel("Hotel California", {1: False, 2: False, 3: False, 4: False, 5: False})
guest1 = Guest("John")
guest2 = Guest("Alice")
hotel.book_room(guest1.name, 1)
hotel.book_room(guest2.name, 2)
print(hotel.get_available_rooms())
print(hotel.get_booked_rooms())
hotel.check_out(guest1.name)
print(hotel.get_available_rooms())
print(hotel.get_booked_rooms())