import cache
import json
import sys
import requests
from config import API_URL, DEFAULT_CITIES_FILE

def load_cities(file_path):
    """Загружает список городов с координатами из JSON."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def get_weather(city_name, lat, lon):
    """Делает запрос к Open-Meteo API."""
    cached = cache.load_cache()
    cache_key = f"{city_name}_{lat}_{lon}"
    if cache_key in cached:
	    return cached[cached_key]
    params = {
        'latitude': lat,
        'longitude': lon,
        'current_weather': True
    }
    
    response = requests.get(API_URL, params=params)
    response.raise_for_status()
    
    data = response.json()
    temp = data['current_weather']['temperature']
    weather_code = data['current_weather']['weathercode']
    
    if weather_code == 0:
        condition = "Ясно"
    elif weather_code in [1, 2, 3]:
        condition = "Облачно"
    elif weather_code in [45, 48]:
        condition = "Туман"
    elif weather_code in [51, 53, 55, 56, 57]:
        condition = "Морось"
    elif weather_code in [61, 63, 65, 66, 67]:
        condition = "Дождь"
    elif weather_code in [71, 73, 75, 77]:
        condition = "Снег"
    else:
        condition = "Другое"
    
    result =  f"{temp}°C, {condition}"
    cached[cache_key] = result
    cache.save_cache(cached)
    return result

def main():
    print("=== Weather CLI ===")
    
    file_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CITIES_FILE
    
    try:
        cities = load_cities(file_path)
        if not cities:
            print("Список городов пуст!")
            return
        
        print(f"\nПрогноз для {len(cities)} городов:")
        print("-" * 40)
        
        for city in cities:
            try:
                weather = get_weather(city['name'], city['lat'], city['lon'])
                print(f"{city['name']}: {weather}")
            except requests.exceptions.RequestException as e:
                print(f"{city['name']}: Ошибка запроса - {e}")
            except KeyError as e:
                print(f"{city['name']}: Ошибка формата данных - {e}")
                
    except FileNotFoundError:
        print(f"Файл {file_path} не найден!")
    except json.JSONDecodeError:
        print(f"Ошибка в формате {file_path}!")

if __name__ == "__main__":
    main()
