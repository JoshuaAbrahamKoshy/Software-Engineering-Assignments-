import matplotlib.pyplot as plt


def quadratic_temperature_model(day, a, b, c):
    temperature = a * day ** 2 + b * day + c
    return temperature


def main():
    a, b, c = 1, -3, 2

    num_days = int(input("Enter the number of days to model: "))

    days = list(range(1, num_days + 1))

    temperatures = [quadratic_temperature_model(day, a, b, c) for day in days]

    plt.plot(days, temperatures, label=f'Temperature: {a}x^2 + {b}x + {c}')
    plt.title('Weather Modeling')
    plt.xlabel('Day')
    plt.ylabel('Temperature (°C)')
    plt.legend()
    plt.show()


main()