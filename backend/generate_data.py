import pandas as pd
import random
from faker import Faker
import os

fake = Faker()

DATA_DIR = "data"

os.makedirs(DATA_DIR, exist_ok=True)

# MOVIES 

movies = []

genres = [
    "Action",
    "Comedy",
    "Sci-Fi",
    "Drama",
    "Thriller"
]

titles = [
    "Stellar Run",
    "Dark Orbit",
    "Last Kingdom",
    "Silent Horizon",
    "Neon Shadows"
]

for i in range(100):

    movies.append({
        "movie_id": i + 1,
        "title": random.choice(titles),
        "genre": random.choice(genres),
        "release_year": random.choice([2024, 2025]),
        "rating": round(random.uniform(5.0, 9.8), 1)
    })

pd.DataFrame(movies).to_csv(
    "data/movies.csv",
    index=False
)

# VIEWERS 

cities = [
    "Delhi",
    "Mumbai",
    "Bangalore",
    "Hyderabad",
    "Chennai"
]

viewers = []

for i in range(500):

    viewers.append({
        "viewer_id": i + 1,
        "name": fake.name(),
        "age": random.randint(18, 60),
        "city": random.choice(cities),
        "subscription": random.choice([
            "Basic",
            "Premium"
        ])
    })

pd.DataFrame(viewers).to_csv(
    "data/viewers.csv",
    index=False
)

# WATCH ACTIVITY 

activity = []

for i in range(3000):

    activity.append({
        "activity_id": i + 1,
        "viewer_id": random.randint(1, 500),
        "movie_id": random.randint(1, 100),
        "watch_minutes": random.randint(5, 180),
        "completed": random.choice([0, 1])
    })

pd.DataFrame(activity).to_csv(
    "data/watch_activity.csv",
    index=False
)

# REVIEWS 

reviews = []

for i in range(1000):

    reviews.append({
        "review_id": i + 1,
        "movie_id": random.randint(1, 100),
        "review": fake.text(),
        "sentiment": random.choice([
            "positive",
            "negative",
            "neutral"
        ])
    })

pd.DataFrame(reviews).to_csv(
    "data/reviews.csv",
    index=False
)

# MARKETING 

marketing = []

for i in range(100):

    marketing.append({
        "movie_id": i + 1,
        "marketing_spend": random.randint(
            10000,
            1000000
        )
    })

pd.DataFrame(marketing).to_csv(
    "data/marketing_spend.csv",
    index=False
)

# REGIONAL 

regional = []

for i in range(500):

    regional.append({
        "city": random.choice(cities),
        "movie_id": random.randint(1, 100),
        "engagement_score": round(
            random.uniform(20, 100),
            2
        )
    })

pd.DataFrame(regional).to_csv(
    "data/regional_performance.csv",
    index=False
)

print("CSV files created.")