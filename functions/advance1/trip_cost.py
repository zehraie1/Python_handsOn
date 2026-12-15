def calculate_trip_cost(days, daily_cost, packaged):
    total_cost = (days * daily_cost)
    if packaged.lower() == "luxury":
        total_cost *= 1.5
    return total_cost


if __name__ == '__main__':
    print("Basic package:",calculate_trip_cost(3,140,"basic"))

