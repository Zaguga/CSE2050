# main.py

def weather_analyze(file_path):
    """Gets everything"""
    highest_tuple = wa.find_highest_temperature(data)
    highest_day = highest_tuple[0]
    highest_temp= highest_tuple[1]

    lowest_tuple = wa.find_lowest_temperature(data)
    lowest_day = lowest_tuple[0]
    lowest_temp = lowest_tuple[1]

    most_rf_tuple = wa.find_day_with_most_rainfall(data)
    most_rf_day = most_rf_tuple[0] 
    most_rf = most_rf_tuple[1]

    my_dict = {'average_temperature': wa.calculate_average_temperature(data),
               'total_rainfall': wa.calculate_total_rainfall(data),
               'highest_temperature': {'date': highest_day, 'temperature': highest_temp},
               'lowest_temperature': {'date': lowest_day, 'temperature': lowest_temp},
               'most_rainfall': {'date': most_rf_day, 'rainfall': most_rf}}
    return my_dict


if __name__ == "__main__":
    
    import weather_analysis as wa
    data = wa.read_weather_data('weather_data.txt')
    results = weather_analyze(data)
    print(results)

    