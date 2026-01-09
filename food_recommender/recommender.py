#!/usr/bin/env python3
"""
Food Preference Recommender
A cute and simple app to recommend food based on your mood, time of day, and preferred cuisine! 🍕🥗
"""

def get_recommendation(mood, time, cuisine):
    """
    Returns a food recommendation based on mood, time, and cuisine.
    """
    recommendations = {
        ('happy', 'breakfast', 'american'): 'Pancakes with maple syrup! 🥞😊',
        ('happy', 'breakfast', 'italian'): 'Croissant with coffee! 🥐☕',
        ('happy', 'breakfast', 'chinese'): 'Dim sum dumplings! 🥟😄',
        ('happy', 'breakfast', 'indian'): 'Masala dosa! 🥞🌶️',
        ('happy', 'lunch', 'american'): 'Cheeseburger and fries! 🍔🍟',
        ('happy', 'lunch', 'italian'): 'Margherita pizza! 🍕😋',
        ('happy', 'lunch', 'chinese'): 'Sweet and sour chicken! 🍗🥡',
        ('happy', 'lunch', 'indian'): 'Butter chicken with naan! 🍛🍞',
        ('happy', 'dinner', 'american'): 'Steak with mashed potatoes! 🥩🥔',
        ('happy', 'dinner', 'italian'): 'Spaghetti carbonara! 🍝🍴',
        ('happy', 'dinner', 'chinese'): 'Kung pao chicken! 🐔🌶️',
        ('happy', 'dinner', 'indian'): 'Biryani! 🍚🍗',
        ('sad', 'breakfast', 'american'): 'Comforting oatmeal! 🥣🤗',
        ('sad', 'breakfast', 'italian'): 'Warm cappuccino and biscotti! ☕🍪',
        ('sad', 'breakfast', 'chinese'): 'Congee with ginger! 🍚🫚',
        ('sad', 'breakfast', 'indian'): 'Chai and samosas! 🍵🥟',
        ('sad', 'lunch', 'american'): 'Grilled cheese sandwich! 🥪❤️',
        ('sad', 'lunch', 'italian'): 'Pasta primavera! 🍝🌱',
        ('sad', 'lunch', 'chinese'): 'Hot and sour soup! 🥣🌶️',
        ('sad', 'lunch', 'indian'): 'Dal tadka with rice! 🍛🍚',
        ('sad', 'dinner', 'american'): 'Chicken noodle soup! 🍲🐔',
        ('sad', 'dinner', 'italian'): 'Risotto with mushrooms! 🍚🍄',
        ('sad', 'dinner', 'chinese'): 'Mapo tofu! 🧄🌶️',
        ('sad', 'dinner', 'indian'): 'Paneer butter masala! 🧀🍛',
        ('stressed', 'breakfast', 'american'): 'Avocado toast! 🥑🍞',
        ('stressed', 'breakfast', 'italian'): 'Smoothie bowl! 🥤🍓',
        ('stressed', 'breakfast', 'chinese'): 'Green tea and steamed buns! 🍵🥟',
        ('stressed', 'breakfast', 'indian'): 'Idli with coconut chutney! 🍚🥥',
        ('stressed', 'lunch', 'american'): 'Salad with grilled chicken! 🥗🍗',
        ('stressed', 'lunch', 'italian'): 'Caprese salad! 🍅🧀',
        ('stressed', 'lunch', 'chinese'): 'Stir-fried vegetables! 🥦🥕',
        ('stressed', 'lunch', 'indian'): 'Chickpea curry! 🍛🌱',
        ('stressed', 'dinner', 'american'): 'Baked salmon! 🐟🍋',
        ('stressed', 'dinner', 'italian'): 'Eggplant parmesan! 🍆🧀',
        ('stressed', 'dinner', 'chinese'): 'Steamed fish with ginger! 🐟🫚',
        ('stressed', 'dinner', 'indian'): 'Tandoori chicken! 🍗🔥',
    }

    key = (mood.lower(), time.lower(), cuisine.lower())
    return recommendations.get(key, "Hmm, let's try something new! How about a smoothie? 🥤😉")

def main():
    print("🍽️ Welcome to the Food Preference Recommender! 🍽️")
    print("Let's find the perfect food for you based on your mood, time, and cuisine! 😊\n")

    # Prompt for mood
    mood = input("How are you feeling today? (happy/sad/stressed) 🌟: ").strip()
    while mood.lower() not in ['happy', 'sad', 'stressed']:
        mood = input("Please choose from happy, sad, or stressed 😊: ").strip()

    # Prompt for time
    time = input("What time is it? (breakfast/lunch/dinner) 🕒: ").strip()
    while time.lower() not in ['breakfast', 'lunch', 'dinner']:
        time = input("Please choose from breakfast, lunch, or dinner 🕒: ").strip()

    # Prompt for cuisine
    cuisine = input("What's your preferred cuisine? (american/italian/chinese/indian) 🌍: ").strip()
    while cuisine.lower() not in ['american', 'italian', 'chinese', 'indian']:
        cuisine = input("Please choose from american, italian, chinese, or indian 🌍: ").strip()

    # Get recommendation
    recommendation = get_recommendation(mood, time, cuisine)
    print(f"\n🎉 Your recommendation: {recommendation} 🎉")
    print("Enjoy your meal! Bon appétit! 🍴😋")

if __name__ == "__main__":
    main()
