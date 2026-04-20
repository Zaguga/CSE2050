#weather_analysis.py

def read_weather_data(file_path: str):
    """get the doc in list of tupels form"""
    list_of_tuples = []
    with open(file_path, 'r') as file:
        lines = file.readlines()
        for line in lines:    
            newline = line.strip()
            element = newline.split(',')
            element[1] = float(element[1])
            element[2] = float(element[2])
            my_tuple = tuple(element)
            list_of_tuples.append(my_tuple)
    return list_of_tuples

def calculate_average_temperature(weather_data):
    """calculates and returns average temp"""
    sum = 0.0
    num_days = 0
    for day in weather_data:
        sum += day[1]
        num_days +=1
    average = sum/num_days
    return average

def calculate_total_rainfall(weather_data):
    """Calculates and returns total rainfall"""
    total_rainfall = 0.0
    for day in weather_data:
        total_rainfall += day[2]
    return total_rainfall

def find_highest_temperature(weather_data):
    """Find the HT and its date"""
    highest_temp = 0.0
    day_of = ""
    for day in weather_data:
        if day[1] > highest_temp:
            highest_temp= day[1]
            day_of = day[0]
    return day_of, highest_temp


def find_lowest_temperature(weather_data):
    """find the LT and its date"""
    lowest_temp = weather_data[0][1]
    day_of = weather_data[0][0]
    for day in weather_data:
        if day[1] < lowest_temp:
            lowest_temp= day[1]
            day_of = day[0]
    return day_of, lowest_temp

def find_day_with_most_rainfall(weather_data):
    """most rainfall and its date"""
    rainfall = 0.0
    day_of = ""
    for day in weather_data:
        if day[2] > rainfall:
            rainfall = day[2]
            day_of = day[0]
    return day_of, rainfall

