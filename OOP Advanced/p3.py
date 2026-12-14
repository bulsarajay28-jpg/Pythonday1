class vehicle:
  
    def start(self):
        print("Vehicle is starting.")
        
    def stop(self):
        print("Vehicle is stopping.")
        
class ElectricVehicle(vehicle):
  
    def start(self):
        print("Electric car is starting silently.")
    
v = vehicle()
e = ElectricVehicle()

print("Base class :")
v.start()
v.stop()

print("\nDerived class :")
e.start()
e.stop()
   