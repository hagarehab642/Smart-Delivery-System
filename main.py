import copy


class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0.0
        self.__delivery_fee = 0.0
        self.description = description      # goes through validation
        self.weight = weight                # goes through validation
        self.__delivery_fee = delivery_fee  # private setter (inside class only)
        self.destination = destination

    # TrackingCode: read-only
    @property
    def tracking_code(self):
        return self.__tracking_code

    # Description: read/write with validation
    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = str(value).strip()

    # Weight: read/write with validation
    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = value

    # DeliveryFee: public getter, no public setter
    @property
    def delivery_fee(self):
        return self.__delivery_fee

    # Calculated property
    @property
    def estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    def print_shipment(self):
        print(f"Tracking Code: {self.tracking_code}")
        print(f"Description: {self.description}")
        print(f"Weight: {self.weight:g} KG")
        print(f"Delivery Fee: {self.delivery_fee:g} EGP")
        print(f"Destination: {self.destination.get_full_address()}")
        print(f"Estimated Cost: {self.estimated_cost:g} EGP")


class DeliveryCenter:
    CAPACITY = 10

    def __init__(self):
        self.__shipments = [None] * DeliveryCenter.CAPACITY

    # "Indexer"
    def __getitem__(self, index):
        if 0 <= index < DeliveryCenter.CAPACITY:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < DeliveryCenter.CAPACITY:
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(DeliveryCenter.CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


def read_number(prompt, cast):
    while True:
        try:
            return cast(input(prompt))
        except ValueError:
            print("Invalid number, try again.")


def read_shipment(n):
    print(f"\nEnter Shipment {n} Data")
    code = input("Tracking Code: ")
    while True:
        try:
            description = input("Description: ")
            weight = read_number("Weight: ", float)
            fee = read_number("Delivery Fee: ", float)
            city = input("City: ")
            street = input("Street: ")
            building = read_number("Building Number: ", int)
            address = DeliveryAddress(city, street, building)
            return Shipment(code, description, weight, fee, address)
        except ValueError as e:
            print(f"Error: {e} Please re-enter the data.")


def main():
    center = DeliveryCenter()

    for n in range(1, 4):
        shipment = read_shipment(n)
        if center.add_shipment(shipment):
            print("\nShipment added successfully.")
        else:
            print("\nDelivery center is full.")

    print("\n--- All Shipments ---")
    for i in range(3):
        s = center[i]
        if s is not None:
            s.print_shipment()
            print()

    code = input("Enter a tracking code to search: ")
    found = None
    for i in range(DeliveryCenter.CAPACITY):
        s = center[i]
        if s is not None and s.tracking_code == code:
            found = s
            break
    if found:
        print(f"Shipment found: {found.tracking_code} - {found.description}")
    else:
        print("Shipment not found.")

    # Copy behavior demo
    print("\n--- DeliveryAddress copy behavior ---")
    original = DeliveryAddress("Cairo", "Tahrir Street", 15)

    alias = original                 # same object (reference copy)
    alias.city = "Giza"
    print("Original after changing alias:", original.get_full_address())
    print("Alias:                        ", alias.get_full_address())

    original = DeliveryAddress("Cairo", "Tahrir Street", 15)
    clone = copy.copy(original)      # real independent copy
    clone.city = "Alexandria"
    print("Original after changing clone:", original.get_full_address())
    print("Clone:                        ", clone.get_full_address())


if __name__ == "__main__":
    main()
