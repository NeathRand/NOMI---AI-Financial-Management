import json
import random

random.seed(0)

MERCHANTS = {
    "coffee": [
        "North Roast Coffee",
        "Maple Street Coffee",
        "Daily Grind Coffee",
        "Copper Cup Coffee",
    ],
    "groceries": [
        "Fresh Valley Market",
        "Green Basket Grocery",
        "Harvest Lane Market",
        "City Fresh Foods",
    ],
    "dining": [
        "Golden Fork Diner",
        "Sakura Sushi House",
        "Nonna's Kitchen",
        "Burger Barn",
    ],
    "transit": [
        "Metro Transit",
        "City Bus Lines",
        "Harbour Ferry",
        "Regional Rail",
    ],
    "subscriptions": [
        "StreamBox",
        "MusicWave",
        "CloudNotes Pro",
        "FitTrack App",
    ],
    "utilities": [
        "NorthGrid Electric",
        "ClearWater Utilities",
        "Metro Internet",
        "City Mobile",
    ],
    "housing": [
        "Maple Court Properties",
        "Downtown Living Group",
        "Harbourview Residences",
        "Student Housing Co",
    ],
    "health": [
        "BrightSmile Dental",
        "CityCare Clinic",
        "ClearView Optical",
        "PhysioWorks Clinic",
    ],
    "shopping": [
        "NorthPeak Clothing",
        "TechNest Electronics",
        "HomeStyle Living",
        "SportZone Outlet",
    ],
    "entertainment": [
        "Galaxy Cinemas",
        "PixelPlay Games",
        "Starlight Theatre",
        "Arcade World",
    ],
    "travel": [
        "SkyNorth Airlines",
        "Maple Hotels",
        "WanderStay Rentals",
        "Northern Rail Journeys",
    ],
    "education": [
        "BrightPath Tutoring",
        "CodeCamp Academy",
        "LearnHub Courses",
        "ExamPrep Services",
    ],
}

AMOUNTS = {
    "coffee": (4, 18),
    "groceries": (25, 160),
    "dining": (12, 85),
    "transit": (3, 6),
    "subscriptions": (8, 25),
    "utilities": (45, 180),
    "housing": (900, 2200),
    "health": (40, 350),
    "shopping": (20, 300),
    "entertainment": (10, 80),
    "travel": (120, 900),
    "education": (30, 600),
}


def make_example(category):
    merchant = random.choice(MERCHANTS[category])
    low, high = AMOUNTS[category]
    amount = random.uniform(low, high)
    store = random.randint(100, 9999)

    if category in (
        "coffee", "groceries", "dining", "health",
        "shopping", "entertainment", "education",
    ):
        text = f"POS DEBIT {merchant.upper()} #{store} TORONTO ON -{amount:.2f}"
    elif category == "transit":
        text = f"{merchant.upper()} FARE PAYMENT -{amount:.2f}"
    elif category == "subscriptions":
        text = f"{merchant.upper()} MONTHLY SUBSCRIPTION -{amount:.2f}"
    elif category == "housing":
        text = f"{merchant.upper()} MONTHLY RENT -{amount:.2f}"
    elif category == "travel":
        text = f"{merchant.upper()} BOOKING -{amount:.2f}"
    else:
        text = f"{merchant.upper()} BILL PAYMENT -{amount:.2f}"

    return {
        "input": text,
        "output": {
            "merchant": merchant,
            "category": category,
            "recurring": category in ("subscriptions", "utilities", "housing"),
            "needs_review": False,
        },
    }


EMPLOYERS= ["BrightWorks Studio", "Northern Logistics", "Maple Health Group", "City Retail Co",]
PEOPLE = ["Alex Morgan", "Jaimie Lee", "Taylor Nguyen", "Sam Patel",]

PLOYERS = [
    "BrightWorks Studio",
    "Northern Logistics",
    "Maple Health Group",
    "City Retail Co",
]

PEOPLE = [
    "Alex Morgan",
    "Jamie Lee",
    "Taylor Nguyen",
    "Sam Patel",
]


def make_tricky_example(category):
    if category == "income":
        merchant = random.choice(EMPLOYERS)
        amount = random.uniform(800, 3200)
        text = f"PAYROLL DEPOSIT {merchant.upper()} +{amount:.2f}"
        recurring = False
        needs_review = False
    elif category == "transfer":
        merchant = random.choice(PEOPLE)
        amount = random.uniform(10, 500)
        text = f"E-TRANSFER SENT TO {merchant.upper()} -{amount:.2f}"
        recurring = False
        needs_review = True
    elif category == "fees":
        merchant = None
        amount = random.uniform(4, 30)
        if random.random() < 0.5:
            text = f"MONTHLY ACCOUNT FEE -{amount:.2f}"
            recurring = True
        else:
            text = f"INTEREST CHARGE -{amount:.2f}"
            recurring = False
        needs_review = False
    else:
        merchant = None
        amount = random.uniform(5, 200)
        code = "".join(
            random.choices("ABCDEFGHJKLMNPQRSTUVWXYZ0123456789", k=6)
        )
        text = f"UNKNOWN POS {code} -{amount:.2f}"
        recurring = False
        needs_review = True

    return {
        "input": text,
        "output": {
            "merchant": merchant,
            "category": category,
            "recurring": recurring,
            "needs_review": needs_review,
        },
    }

PHARMACIES = ["CarePlus Pharmacy", "HealthMart Pharmacy", "Wellness Drug Store"]
BIG_BOX = ["MegaMart Superstore", "ValueDepot Warehouse", "GrandMart Wholesale"]
RESTAURANTS = ["Noodle House", "Pizza Palace", "Taco Truck Co"]
RIDESHARE = ["CityRide", "MetroCab", "SwiftRide"]


def make_special_example(kind):
    store = random.randint(100, 9999)

    if kind == "pharmacy":
        merchant = random.choice(PHARMACIES)
        category = "health"
        amount = random.uniform(8, 90)
        text = f"POS DEBIT {merchant.upper()} #{store} TORONTO ON -{amount:.2f}"
        needs_review = True
    elif kind == "big_box":
        merchant = random.choice(BIG_BOX)
        category = "shopping"
        amount = random.uniform(40, 320)
        text = f"POS DEBIT {merchant.upper()} #{store} TORONTO ON -{amount:.2f}"
        needs_review = True
    elif kind == "delivery":
        merchant = random.choice(RESTAURANTS)
        category = "dining"
        amount = random.uniform(15, 65)
        text = f"QUICKEATS *{merchant.upper()} -{amount:.2f}"
        needs_review = False
    elif kind == "rideshare":
        merchant = random.choice(RIDESHARE)
        category = "transit"
        amount = random.uniform(9, 45)
        text = f"{merchant.upper()} TRIP -{amount:.2f}"
        needs_review = False
    else:
        category = random.choice(["coffee", "groceries"])
        merchant = random.choice(MERCHANTS[category])
        amount = random.uniform(4, 60)
        text = f"REFUND {merchant.upper()} +{amount:.2f}"
        needs_review = False

    return {
        "input": text,
        "output": {
            "merchant": merchant,
            "category": category,
            "recurring": False,
            "needs_review": needs_review,
        },
    }

categories = list(MERCHANTS) + ["income", "transfer", "fees", "other"]

rows = []
for i in range(800):
    category = categories[i % len(categories)]
    if category in ("income", "transfer", "fees", "other"):
        rows.append(make_tricky_example(category))
    else:
        rows.append(make_example(category))

special_kinds = ["pharmacy", "big_box", "delivery", "rideshare", "refund"]
for i in range(250):
    kind = special_kinds[i % len(special_kinds)]
    rows.append(make_special_example(kind))

seen_inputs = set()
unique_rows = []
for row in rows:
    if row["input"] not in seen_inputs:
        seen_inputs.add(row["input"])
        unique_rows.append(row)
rows = unique_rows

while len(rows) < 1050:
    category = random.choice(categories)
    if category in ("income", "transfer", "fees", "other"):
        row = make_tricky_example(category)
    else:
        row = make_example(category)
    if row["input"] not in seen_inputs:
        seen_inputs.add(row["input"])
        rows.append(row)

print("unique rows:", len(rows))

random.shuffle(rows)

train_rows = rows[:800]
valid_rows = rows[800:900]
test_rows = rows[900:]


def write_rows(path, rows_to_write):
    with open(path, "w") as f:
        for row in rows_to_write:
            f.write(json.dumps(row) + "\n")
    print(path, len(rows_to_write), "rows")


write_rows("data/train.jsonl", train_rows)
write_rows("data/valid.jsonl", valid_rows)
write_rows("data/test.jsonl", test_rows)