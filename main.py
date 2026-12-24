# COURIER CHARGE CALCULATOR

# Courier service rates
service_rates = {
    "standard": (30, 10, 1),
    "express": (50, 20, 2)
}

# Store booking details
bookings = []

# Store tracking status
tracking_status = {}

# Store unique tracking IDs
tracking_ids = set()

# Tracking number
tracking_number = 1001

while True:
    print("\n===== MAIN MENU =====")
    print("1. Calculate Courier Charges")
    print("2. Check Tracking Status")
    print("3. Update Tracking Status")
    print("4. Delivery Date Estimator")
        
    choice = input("Enter your choice: ")

    # Calculate Courier Charges
    if choice == "1":
        weight = float(input("Enter weight: "))
        distance = float(input("Enter distance: "))

        if weight <= 0 or distance <= 0:
            print("Please enter positive values")
            continue

        service = input("Enter service: ").lower()

        if service == "standard":
             rates = service_rates["standard"]
        elif service == "express":
             rates = service_rates["express"]
        else:
             print("Invalid service")
             continue

        charge = rates[0] + weight * rates[1] + distance * rates[2]  
        # Generate Tracking ID
        tracking_id = "CR" + str(tracking_number)
        tracking_number += 1

        tracking_ids.add(tracking_id)
        tracking_status[tracking_id] = "Booked"

        bookings.append([weight, distance, service, charge])

        print("Total Charge: Rs.", charge)
        print("Your Tracking ID:", tracking_id)
        print("Service:", service.title())

    # Check Tracking Status
    elif choice == "2":
        search_id = input("Enter Tracking ID: ").strip().upper()

        if search_id in tracking_ids:
            print("Status:", tracking_status[search_id])
        else:
            print("Tracking ID not found")

    # Update Tracking Status
    elif choice == "3":
        tracking_id = input("Enter Tracking ID: ").strip().upper()

        if tracking_id in tracking_status:
            print("1. Booked")
            print("2. In Transit")
            print("3. Delivered")

            status = input("Choose status: ")

            if status == "1":
                tracking_status[tracking_id] = "Booked"
            elif status == "2":
                tracking_status[tracking_id] = "In Transit"
            elif status == "3":
                tracking_status[tracking_id] = "Delivered"
            else:
                print("Invalid status choice")
                continue
            print("Status updated!")
        else:
            print("Tracking ID not found")

    # Delivery Date Estimator
    elif choice == "4":
        service = input("Enter service: ").lower()
        customer_name = input("Enter customer name: ").strip()
        customer_name = customer_name.upper()
        print("Customer Name:", customer_name)

        if service == "standard":
            print("Delivery in 5 days")
        elif service == "express":
            print("Delivery in 2 days")     
        else:
            print("Invalid service")

    else:
        print("Invalid menu choice")
        