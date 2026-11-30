from random import randint, choice


class Train:
    stations = ["Lahore", "Karachi", "Islamabad", "Peshawar", "Multan", "Quetta", "Faisalabad"]

    def __init__(self, traino=None):
        self.traino = traino if traino is not None else randint(122, 1222)

    def book(self, fro, to):
        print(f"Ticket is booked in train no: {self.traino}\nFrom: {fro}\nTo: {to}")

    def getstatus(self):
        print(f"Train status is: {self.traino}")

    def getfare(self, fro, to, fare=None):
        if fare is None:
            fare = randint(500, 5000)
        print(f"Ticket fare in train no: {self.traino}\nFrom: {fro}\nTo: {to} is {fare}")


train = Train()
from_station = choice(Train.stations)
to_station = choice([station for station in Train.stations if station != from_station])
fare = randint(500, 5000)

train.book(from_station, to_station)
train.getstatus()
train.getfare(from_station, to_station, fare)
