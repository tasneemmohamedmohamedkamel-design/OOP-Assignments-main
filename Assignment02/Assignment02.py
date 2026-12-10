class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        self.__tracking_code = tracking_code
        self.set_description(description)
        self.set_weight(weight)
        self.__set_delivery_fee(delivery_fee)
        self.set_destination(destination)
        self.delivery_address = delivery_address  # public: a DeliveryAddress object (has-a)

    # TrackingCode: read-only from outside (getter only, no setter)
    def get_tracking_code(self):
        return self.__tracking_code

    def get_description(self):
        return self.__description

    def set_description(self, description):
        if description.strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = description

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

    def get_destination(self):
        return self.__destination

    def set_destination(self, destination):
        if destination.strip() == "":
            raise ValueError("Destination cannot be empty.")
        self.__destination = destination

    # EstimatedCost: DeliveryFee + (Weight x 5)
    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)

    def print_shipment(self):
        print(f"Tracking Code       : {self.get_tracking_code()}")
        print(f"Description         : {self.get_description()}")
        print(f"Weight              : {self.get_weight():g} KG")
        print(f"Delivery Fee        : {self.get_delivery_fee():.2f} EGP")
        print(f"Destination         : {self.get_destination()}")
        print(f"Delivery Address    : {self.delivery_address.get_full_address()}")
        # get_estimated_cost() runs the child's version if the child overrides it
        print(f"Estimated Cost      : {self.get_estimated_cost():.2f} EGP")


class StandardShipment(Shipment):
    # No extra properties: everything is inherited from Shipment

    def print_shipment(self):
        print("Standard Shipment")
        super().print_shipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.set_extra_fee(extra_fee)

    def get_extra_fee(self):
        return self.__extra_fee

    def set_extra_fee(self, extra_fee):
        if extra_fee < 0:
            raise ValueError("Extra fee must be greater than or equal to 0.")
        self.__extra_fee = extra_fee

    # Override: DeliveryFee + (Weight x 5) + ExtraFee
    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.get_extra_fee()

    def print_shipment(self):
        print("Express Shipment")
        super().print_shipment()
        print(f"Extra Fee           : {self.get_extra_fee():.2f} EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address,
                 destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.set_destination_country(destination_country)
        self.set_customs_fee(customs_fee)

    def get_destination_country(self):
        return self.__destination_country

    def set_destination_country(self, destination_country):
        if destination_country is None or destination_country.strip() == "":
            raise ValueError("Destination country cannot be empty.")
        self.__destination_country = destination_country

    def get_customs_fee(self):
        return self.__customs_fee

    def set_customs_fee(self, customs_fee):
        if customs_fee < 0:
            raise ValueError("Customs fee must be greater than or equal to 0.")
        self.__customs_fee = customs_fee

    # Override: DeliveryFee + (Weight x 5) + CustomsFee
    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.get_customs_fee()

    def print_shipment(self):
        print("International Shipment")
        super().print_shipment()
        print(f"Destination Country : {self.get_destination_country()}")
        print(f"Customs Fee         : {self.get_customs_fee():.2f} EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = [None] * 20  # private list, up to 20 shipments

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

    def remove_shipment(self, tracking_code):
        for i in range(len(self.__shipments)):
            shipment = self.__shipments[i]
            if shipment is not None and shipment.get_tracking_code() == tracking_code:
                self.__shipments[i] = None
                return True
        return False

    def print_all_shipments(self):
        print("=============================================")
        print(f"Delivery Center : {self.center_name}")
        print("=============================================")
        for shipment in self.__shipments:
            if shipment is not None:
                shipment.print_shipment()
                print("---------------------------------------------")


# Input helpers: keep asking until the value is valid

def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text != "":
            return text
        print("Invalid: this value cannot be empty. Try again.")


def read_number(prompt, allow_zero=False):
    while True:
        try:
            number = float(input(prompt))
        except ValueError:
            print("Invalid: please enter a number. Try again.")
            continue
        if number > 0 or (allow_zero and number == 0):
            return number
        if allow_zero:
            print("Invalid: the number must be 0 or more. Try again.")
        else:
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


def read_common_data(title):
    print(f"\n--- {title} ---")
    tracking_code = read_text("Tracking Code: ")
    description = read_text("Description: ")
    weight = read_number("Weight (KG): ")
    delivery_fee = read_number("Delivery Fee (EGP): ")
    destination = read_text("Destination City: ")
    street = read_text("Street: ")
    building_number = read_whole_number("Building Number: ")
    address = DeliveryAddress(destination, street, building_number)
    return tracking_code, description, weight, delivery_fee, destination, address


def main():
    # 1 + 2. Create a DeliveryCenter with a name read from the user
    print("Enter Delivery Center Name:")
    center = DeliveryCenter(read_text(""))

    # 3 + 6. Create one StandardShipment from user input
    code, description, weight, fee, destination, address = read_common_data("Standard Shipment")
    standard = StandardShipment(code, description, weight, fee, destination, address)

    # 4 + 6. Create one ExpressShipment from user input
    code, description, weight, fee, destination, address = read_common_data("Express Shipment")
    extra_fee = read_number("Extra Fee (EGP): ", allow_zero=True)
    express = ExpressShipment(code, description, weight, fee, destination, address, extra_fee)

    # 5 + 6. Create one InternationalShipment from user input
    code, description, weight, fee, destination, address = read_common_data("International Shipment")
    country = read_text("Destination Country: ")
    customs_fee = read_number("Customs Fee (EGP): ", allow_zero=True)
    international = InternationalShipment(code, description, weight, fee, destination, address,
                                          country, customs_fee)

    # 7. Add the shipments to the delivery center
    print()
    for shipment in [standard, express, international]:
        if center.add_shipment(shipment):
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full.")

    # 8. Print all shipments
    print()
    center.print_all_shipments()

    # 9. Search for a shipment using its tracking code (with the indexer)
    code = read_text("\nEnter a tracking code to search: ")
    found = None
    for i in range(20):
        shipment = center[i]
        if shipment is not None and shipment.get_tracking_code() == code:
            found = shipment
            break

    if found is not None:
        print("\nShipment found:")
        found.print_shipment()
    else:
        print("Shipment not found.")

    # 10. Remove one shipment using its tracking code
    code = read_text("\nEnter a tracking code to remove: ")
    if center.remove_shipment(code):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment not found.")

    # 11. Print the remaining shipments
    print("\nRemaining Shipments:")
    center.print_all_shipments()


if __name__ == "__main__":
    main()
