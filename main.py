import requests
import random

class ContentGenerator:
    def __init__(self):
        # We can use some static high-quality facts if the API is down or for variety
        self.fallback_facts = [
            "Honey never spoils. Archaeologists have found pots of honey in ancient Egyptian tombs that are over 3,000 years old and still perfectly edible.",
            "Octopuses have three hearts. Two pump blood to the gills, while the third pumps it to the rest of the body.",
            "Bananas are berries, but strawberries aren't. In botanical terms, a berry is a fruit produced from the ovary of a single flower.",
            "The Eiffel Tower can be 15 cm taller during the summer, due to thermal expansion meaning the iron heats up, the particles plot more kinetically and take up more space.",
            "A day on Venus is longer than a year on Venus. It takes Venus longer to rotate on its axis than it does to orbit the Sun.",
            "The heart of a shrimp is located in its head.",
            "A single strand of spaghetti is called a 'spaghetto'.",
            "Wombat poop is cube-shaped. This helps it stay in place and mark their territory."
        ]

    def get_fact(self):
        try:
            # Using the Useless Facts API as a primary source
            response = requests.get("https://uselessfacts.jsph.pl/api/v2/facts/random?language=en", timeout=5)
            if response.status_code == 200:
                fact = response.json().get('text')
                # Filter out very short or weirdly formatted facts
                if fact and len(fact) > 20:
                    return fact
        except Exception as e:
            print(f"Error fetching from API: {e}")
        
        return random.choice(self.fallback_facts)

if __name__ == "__main__":
    generator = ContentGenerator()
    print(generator.get_fact())
