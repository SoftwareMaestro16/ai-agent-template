"""
TOOLS (ИНСТРУМЕНТЫ) ДЛЯ АГЕНТА
===============================

Tools - это функции, которые агент может вызывать.
Декоратор @tool регистрирует функцию как инструмент.

АРГУМЕНТЫ ДЕКОРАТОРА @tool:
- name: название (по умолчанию = имя функции)
- description: описание для модели (по умолчанию = docstring)
- return_direct: вернуть результат напрямую без обработки

ПРИМЕР:
@tool
def my_tool(param: str) -> str:
    '''Description for the model.'''
    return result
"""

from langchain.tools import tool
from datetime import datetime
import requests
import os
from typing import List


# ============================================================================
# БАЗОВЫЕ TOOLS
# ============================================================================

@tool
def get_current_time(timezone: str = "UTC") -> str:
    """Get current time and date.
    
    Args:
        timezone: Timezone name (default: UTC)
        
    Returns:
        Current time and date
    """
    now = datetime.now()
    return f"Current time ({timezone}): {now.strftime('%Y-%m-%d %H:%M:%S, %A')}"


@tool
def calculate(expression: str) -> str:
    """Performs arithmetic calculations. Use for any math problems.
    
    Args:
        expression: Math expression (e.g., '2 + 2', '10 * 5')
        
    Returns:
        Calculation result
    """
    try:
        # Безопасное вычисление - только математические операции
        allowed = set('0123456789+-*/()., ')
        if not all(c in allowed for c in expression):
            return "Error: Only basic math operations allowed"
        
        result = eval(expression, {"__builtins__": {}}, {})
        return f"{expression} = {result}"
    except ZeroDivisionError:
        return "Error: Division by zero"
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_weather(city: str) -> str:
    """Get current weather for a city.
    
    Args:
        city: City name (e.g., 'London', 'Moscow', 'Tokyo')
        
    Returns:
        Weather information
    """
    try:
        # Используем бесплатный API Open-Meteo (не требует ключа)
        # Сначала получаем координаты города через Nominatim
        geocode_url = f"https://nominatim.openstreetmap.org/search?q={city}&format=json&limit=1"
        headers = {'User-Agent': 'WeatherBot/1.0'}
        
        geo_response = requests.get(geocode_url, headers=headers, timeout=10)
        
        if geo_response.status_code == 200 and geo_response.json():
            geo_data = geo_response.json()[0]
            lat = geo_data['lat']
            lon = geo_data['lon']
            
            # Получаем погоду через Open-Meteo
            weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code&timezone=auto"
            weather_response = requests.get(weather_url, timeout=10)
            
            if weather_response.status_code == 200:
                data = weather_response.json()
                current = data['current']
                
                # Расшифровка weather_code
                weather_codes = {
                    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
                    45: "Foggy", 48: "Foggy", 51: "Light drizzle", 53: "Drizzle", 
                    55: "Heavy drizzle", 61: "Light rain", 63: "Rain", 65: "Heavy rain",
                    71: "Light snow", 73: "Snow", 75: "Heavy snow", 80: "Rain showers",
                    81: "Rain showers", 82: "Heavy rain showers", 95: "Thunderstorm"
                }
                condition = weather_codes.get(current.get('weather_code', 0), "Unknown")
                
                return f"""Weather in {city}:
🌡️  Temperature: {current['temperature_2m']}°C
☁️  Condition: {condition}
💧 Humidity: {current['relative_humidity_2m']}%
💨 Wind: {current['wind_speed_10m']} km/h"""
            else:
                return f"Could not fetch weather data for {city}"
        else:
            return f"City '{city}' not found. Please check the spelling."
    except requests.exceptions.Timeout:
        return f"Request timed out while fetching weather for {city}. Please try again."
    except Exception as e:
        return f"Error getting weather: {str(e)}"


@tool
def count_words(text: str) -> str:
    """Count words and characters in text.
    
    Args:
        text: Text to analyze
        
    Returns:
        Text statistics
    """
    words = text.split()
    return f"""Text statistics:
Words: {len(words)}
Characters: {len(text)}
Characters (no spaces): {len(text.replace(' ', ''))}"""


# ============================================================================
# RAG TOOL - ПОИСК ПО БАЗЕ ЗНАНИЙ
# ============================================================================

def _load_knowledge_base() -> str:
    """Загружает базу знаний из файла knowledge.txt"""
    knowledge_file = "knowledge.txt"
    if os.path.exists(knowledge_file):
        with open(knowledge_file, 'r', encoding='utf-8') as f:
            return f.read()
    return ""


def _simple_search(query: str, text: str, top_k: int = 3) -> List[str]:
    """
    Простой поиск релевантных параграфов по ключевым словам.
    
    Args:
        query: Поисковый запрос
        text: Текст для поиска
        top_k: Количество результатов
        
    Returns:
        Список релевантных параграфов
    """
    # Разбиваем текст на параграфы
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    
    # Нормализуем запрос
    query_lower = query.lower()
    query_words = set(query_lower.split())
    
    # Подсчитываем релевантность каждого параграфа
    scored_paragraphs = []
    for para in paragraphs:
        para_lower = para.lower()
        
        # Подсчет совпадений слов
        score = sum(1 for word in query_words if word in para_lower)
        
        # Бонус за точное совпадение фразы
        if query_lower in para_lower:
            score += 10
        
        if score > 0:
            scored_paragraphs.append((score, para))
    
    # Сортируем по релевантности и берем top_k
    scored_paragraphs.sort(reverse=True, key=lambda x: x[0])
    return [para for score, para in scored_paragraphs[:top_k]]


@tool
def search_ton_knowledge(query: str) -> str:
    """Search the TON smart contract development knowledge base. Use this tool when user asks about TON blockchain, smart contracts, Tolk, Tact, FunC languages, TVM, Blueprint, or TON development tools.
    
    IMPORTANT: This knowledge base contains ONLY general information about TON development. It does NOT contain:
    - Code examples or snippets
    - Specific method implementations
    - Detailed API documentation
    
    Args:
        query: Search query about TON development (e.g., 'What is Tolk?', 'How to start TON development?', 'Difference between Tact and FunC')
        
    Returns:
        Relevant information from the knowledge base or a message that information is not available
    """
    try:
        # Загружаем базу знаний
        knowledge = _load_knowledge_base()
        
        if not knowledge:
            return "Knowledge base is empty or not found. Please check knowledge.txt file."
        
        # Ищем релевантные параграфы
        relevant_paragraphs = _simple_search(query, knowledge, top_k=3)
        
        if not relevant_paragraphs:
            return f"❌ В базе знаний нет информации по запросу: '{query}'.\n\nБаза знаний содержит только общую информацию о разработке смарт-контрактов на TON (языки Tolk, Tact, FunC и инструменты разработки), но НЕ содержит примеров кода или детальной технической документации."
        
        # Формируем ответ
        result = f"📚 Найдена информация по запросу: {query}\n\n"
        result += "\n\n---\n\n".join(relevant_paragraphs)
        result += "\n\n⚠️ ВАЖНО: База знаний содержит только общую информацию. Примеры кода и детальная техническая документация в ней отсутствуют."
        
        return result
        
    except Exception as e:
        return f"Error searching knowledge base: {str(e)}"


# ============================================================================
# ЭКСПОРТ ВСЕХ TOOLS
# ============================================================================

def get_all_tools():
    """
    Возвращает список всех доступных tools.
    Используйте эту функцию для передачи tools в агента.
    """
    return [
        get_current_time,
        calculate,
        get_weather,
        count_words,
        search_ton_knowledge,
    ]


# ============================================================================
# ПРИМЕР ДОБАВЛЕНИЯ СВОЕГО TOOL
# ============================================================================

# Раскомментируйте и адаптируйте под свои нужды:

# @tool
# def my_custom_tool(param: str) -> str:
#     """Description of what this tool does."""
#     # Ваша логика здесь
#     result = f"Processed: {param}"
#     return result

# Не забудьте добавить в get_all_tools():
# return [
#     get_current_time,
#     calculate,
#     get_weather,
#     count_words,
#     my_custom_tool,  # <-- добавьте сюда
# ]



