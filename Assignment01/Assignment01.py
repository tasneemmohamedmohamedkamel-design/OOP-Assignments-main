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
        self.set_description(description)
        self.set_weight(weight)
        self.__set_delivery_fee(delivery_fee)
        self.destination = destination  # public: a DeliveryAddress object

    # TrackingCode: read-only from outside (getter only, no setter)
    def get_tracking_code(self):
        return self.__tracking_code

    # Description: read/write with validation
    def get_description(self):
        return self.__description

    def set_description(self, description):
        if description.strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = description

    # Weight: read/write with validation
    def get_weight(self):
        return self.__weight

    def set_weight(self, weight):
        if weight <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = weight

    # DeliveryFee: public getter, private setter
    def get_delivery_fee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, delivery_fee):
        if delivery_fee <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self.__delivery_fee = delivery_fee

    # EstimatedCost: calculated every time, not stored
    def get_estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)

    def print_shipment(self):
        print(f"Tracking Code  : {self.get_tracking_code()}")
        print(f"Description    : {self.get_description()}")
        print(f"Weight         : {self.get_weight():g} KG")
        print(f"Delivery Fee   : {self.get_delivery_fee():.2f} EGP")
        print(f"Destination    : {self.destination.get_full_address()}")
        print(f"Estimated Cost : {self.get_estimated_cost():.2f} EGP")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10  # private list, up to 10 shipments

    # Indexer get: center[index] -> the shipment, or None if the index is invalid
    def __getitem__(self, index):
        if 0 <= index < len(self.__shipments):
            return self.__shipments[index]
        return None

    # Indexer set: center[index] = shipment -> does nothing if the index is invalid
    def __setitem__(self, index, shipment):
        if 0 <= index < len(self.__shipments):
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


# Input helpers: keep asking until the value is valid

def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text != "":
            return text
        print("Invalid: this value cannot be empty. Try again.")


def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
        except ValueError:
            print("Invalid: please enter a number. Try again.")
            continue
        if number > 0:
            return number
        print("Invalid: the number must be greater than 0. Try again.")


def read_whole_number(prompt):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Invalid: please enter a whole number. Try again.")
            continue
        if number > 0:
            return number
        print("Invalid: the number must be greater than 0. Try again.")


def main():
    # a. Create a DeliveryCenter
    center = DeliveryCenter()

    # b + c. Read three shipments, create them, and add them to the center
    for i in range(1, 4):
        print(f"\n--- Shipment {i} of 3 ---")
        tracking_code = read_text("Tracking Code: ")
        description = read_text("Description: ")
        weight = read_number("Weight (KG): ")
        delivery_fee = read_number("Delivery Fee (EGP): ")
        city = read_text("City: ")
        street = read_text("Street: ")
        building_number = read_whole_number("Building Number: ")

        address = DeliveryAddress(city, street, building_number)
        shipment = Shipment(tracking_code, description, weight, delivery_fee, address)

        if center.add_shipment(shipment):
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full.")

    # d. Print the three shipments using the indexer
    print("\n========== All Shipments ==========")
    for i in range(3):
        center[i].print_shipment()
        print("-----------------------------------")

    # e + f. Search for a shipment by tracking code
    code = read_text("\nEnter a tracking code to search: ")
    found = None
    for i in range(10):
        shipment = center[i]
        if shipment is not None and shipment.get_tracking_code() == code:
            found = shipment
            break

    if found is not None:
        found.print_shipment()
    else:
        print("Shipment not found.")

    # g. DeliveryAddress copy behaviour
    print("\n========== DeliveryAddress Copy Behavior ==========")
    address1 = DeliveryAddress("Cairo", "Tahrir", 10)
    address2 = address1      # copies the reference: both variables point to the SAME object
    address2.city = "Giza"   # modify the copy
    print(f"address1: {address1.get_full_address()}")
    print(f"address2: {address2.get_full_address()}")
    print("Both changed, because a class object is copied by reference, not by value.")


if __name__ == "__main__":
    main()
