import sys

def calculate_average(values):
    if len(values) == 0:
        return 0
    return sum(values) / len(values)

def profit_category(total_revenue):
    if total_revenue < 10000:
        return "Loss"
    elif 10000 <= total_revenue < 30000:
        return "Average Profit"
    else:
        return "High Profit"

if __name__ == "__main__":

    script_name = sys.argv[0]

    # Expected arguments:
    # 1: Cinema Name
    # 2: Location
    # 3: Movie Name
    # 4+: Ticket Prices

    if len(sys.argv) > 4:
        cinema_name = sys.argv[1]
        location = sys.argv[2]
        movie_name = sys.argv[3]

        try:
            ticket_prices = list(map(int, sys.argv[4:]))
        except ValueError:
            print("Error: Ticket prices must be numeric values only.")
            sys.exit(1)

            print("User provided cinema details:")
    else:
        cinema_name = "PVR Cinemas"
        location = "Bangalore"
        movie_name = "Sample Movie"
        ticket_prices = [150, 200, 180, 220, 250]

        print("No input given - using default values:")

    total_tickets = len(ticket_prices)
    total_revenue = sum(ticket_prices)
    average_price = calculate_average(ticket_prices)
    category = profit_category(total_revenue)

    print("\n========== Cinema Ticket Revenue Details ==========")
    print("Script Name:", script_name)
    print("Cinema Name:", cinema_name)
    print("Location:", location)
    print("Movie Name:", movie_name)
    print("Ticket Prices:", ticket_prices)
    print("Total Tickets Sold:", total_tickets)
    print("Total Revenue:", total_revenue)
    print("Average Ticket Price:", average_price)
    print("Lowest Ticket Price:", min(ticket_prices))
    print("Highest Ticket Price:", max(ticket_prices))
    print("Profit Category:", category)

