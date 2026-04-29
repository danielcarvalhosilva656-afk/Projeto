# --- CUSTOM DATA STRUCTURE ---
class ArrayList:
    def __init__(self):
        self.MEMORY_SPACE = 5  # Initial capacity
        self.lastPosition = 0
        self.array = [None] * self.MEMORY_SPACE
        
    def get(self, position: int):
        if (position < 0 or position > (self.size() - 1)):
            raise IndexError("Index out of bounds exception")
        return self.array[position]
    
    def updateRemoveArray(self, start: int, end: int):
        for index in range(start, end):
            self.array[index] = self.array[index + 1]
        self.lastPosition -= 1
        
    def updateInsertArray(self, start: int, end: int):
        for index in range(start, end, -1):
            self.array[index] = self.array[index - 1]
        self.lastPosition += 1
        
    def add(self, value):
        if (self.lastPosition == self.capacity()):
            self.resizeMemory()
        self.array[self.lastPosition] = value
        self.lastPosition += 1
        
    def insertAt(self, value, position: int):
        if (position < 0 or position > self.lastPosition):
            raise IndexError("Index out of bounds exception")
        if (self.lastPosition == self.capacity()):
            self.resizeMemory()
        self.updateInsertArray(self.lastPosition, position)
        self.array[position] = value
        
    def removeAt(self, position: int):
        if (position < 0 or position > (self.size() - 1)):
            raise IndexError("Index out of bounds exception")
        copy = self.array[position]
        self.updateRemoveArray(position, self.size() - 1)
        return copy
    
    def capacity(self):
        return len(self.array)
    
    def size(self):
        return self.lastPosition 

    def resizeMemory(self):
        print("\n[LOG] Resizing memory: Doubling capacity...")
        newArray = [None] * (self.capacity() * 2)
        for position in range(self.capacity()):
            newArray[position] = self.array[position]
        self.array = newArray

# --- BUSINESS LOGIC CLASS ---
class Vehicle:
    def __init__(self, plate, model):
        self.plate = plate
        self.model = model

    def __str__(self):
        return f"Plate: {self.plate} | Model: {self.model}"

# --- INTERACTIVE SYSTEM ---
def main_menu():
    fleet = ArrayList()
    
    while True:
        print("\n" + "="*40)
        print("      FLEET MANAGEMENT SYSTEM")
        print("="*40)
        print(f"Capacity: {fleet.capacity()} | Elements: {fleet.size()}")
        print("1. Add Vehicle")
        print("2. Insert at Specific Position")
        print("3. Remove Vehicle by Index")
        print("4. List All Vehicles")
        print("5. Clear All Data")
        print("0. Exit")
        
        choice = input("\nSelect an option: ")

        if choice == "1":
            p = input("Enter License Plate: ")
            m = input("Enter Vehicle Model: ")
            fleet.add(Vehicle(p, m))
            print("✔ Vehicle added successfully!")

        elif choice == "2":
            try:
                idx = int(input(f"Enter position (0 to {fleet.size()}): "))
                p = input("Enter License Plate: ")
                m = input("Enter Vehicle Model: ")
                fleet.insertAt(Vehicle(p, m), idx)
                print("✔ Vehicle inserted successfully!")
            except Exception as e:
                print(f"❌ Error: {e}")

        elif choice == "3":
            try:
                idx = int(input(f"Enter index to remove (0 to {fleet.size()-1}): "))
                removed = fleet.removeAt(idx)
                print(f"✔ Vehicle [{removed.plate}] removed from system.")
            except Exception as e:
                print(f"❌ Error: {e}")

        elif choice == "4":
            print("\n--- CURRENT FLEET LIST ---")
            if fleet.size() == 0:
                print("The fleet is currently empty.")
            else:
                for i in range(fleet.size()):
                    print(f"Index [{i}]: {fleet.get(i)}")

        elif choice == "5":
            fleet.lastPosition = 0
            print("✔ Fleet cleared. Memory space remains allocated.")

        elif choice == "0":
            print("Exiting system... Goodbye!")
            break
        else:
            print("Invalid option! Please try again.")

if __name__ == "__main__":
    main_menu()