import math

# Global variable
station_name = "Kathmandu Weather Station"

temperatures = [18.4, 22.1, 15.7, 29.3, 11.8, 25.6, 19.2]


def get_average(temps):
    """Returns the mean temperature."""
    return sum(temps) / len(temps)


def get_deviation(temps):
    """Returns the standard deviation using math.sqrt."""

    # Local variable: mean exists only inside this function
    mean = get_average(temps)

    # Calculate variance
    variance = sum((temp - mean) ** 2 for temp in temps) / len(temps)

    # Calculate standard deviation using math.sqrt
    deviation = math.sqrt(variance)

    return deviation


def get_summary(temps):
    """Prints temperature summary."""
    print("===================================")
    print(station_name)
    print("Temperature Summary")
    print("===================================")

    minimum = min(temps)
    maximum = max(temps)
    average = get_average(temps)
    deviation = get_deviation(temps)

    print(f"Minimum Temperature: {minimum:.2f}°C")
    print(f"Maximum Temperature: {maximum:.2f}°C")
    print(f"Average Temperature: {average:.2f}°C")
    print(f"Standard Deviation: {deviation:.2f}°C")


# The variable 'mean' is local to get_deviation()
# print(mean)  # This would cause NameError because mean is not accessible outside the function.


# Call the function
get_summary(temperatures)