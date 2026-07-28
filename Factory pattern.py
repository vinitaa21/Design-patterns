# Factory Method Pattern - Vehicle Ordering System

class Vehicle:
    def drive(self):
        print("Driving vehicle...")

class Car(Vehicle):
    def drive(self):
        print("Driving a Car")

class Bike(Vehicle):
    def drive(self):
        print("Riding a Bike")

class Bus(Vehicle):
    def drive(self):
        print("Driving a Bus")


class VehicleFactory:
    @staticmethod
    def get_vehicle(vehicle_type):
        if vehicle_type == "car":
            return Car()
        elif vehicle_type == "bike":
            return Bike()
        elif vehicle_type == "bus":
            return Bus()
        return None


vehicle_type = input("Enter vehicle type: ").lower()

vehicle = VehicleFactory.get_vehicle(vehicle_type)

if vehicle:
    vehicle.drive()
else:
    print("Vehicle not available")

    #Output:
    #Enter vehicle type: bus
    #Driving a Bus