import datetime
import random

# Crop data for 50+ crops
crops_data = {
    'Wheat': {
        'temperature_range': (10, 25),
        'rainfall_range': (400, 700),
        'ph_range': (6.0, 7.5),
        'seed_rate': 125,
        'sowing_time': 'November-December',
        'irrigation_schedule': [25, 50, 75, 100],
        'maturity_period': 120,
        'moisture_level': 60,
        'pests': ['Aphids', 'Cutworms', 'Termites'],
        'diseases': ['Rust', 'Smut', 'Blight', 'Powdery Mildew']
    },
    'Rice': {
        'temperature_range': (20, 35),
        'rainfall_range': (1000, 2000),
        'ph_range': (5.5, 6.5),
        'seed_rate': 80,
        'sowing_time': 'June-August',
        'irrigation_schedule': [15, 45, 90],
        'maturity_period': 150,
        'moisture_level': 70,
        'pests': ['Snails', 'Insects', 'Bugs'],
        'diseases': ['Blast', 'Rust', 'Black Fungal']
    },
    'Maize': {
        'temperature_range': (18, 27),
        'rainfall_range': (500, 800),
        'ph_range': (5.5, 7.0),
        'seed_rate': 20,
        'sowing_time': 'June-July',
        'irrigation_schedule': [10, 30, 60],
        'maturity_period': 90,
        'moisture_level': 50,
        'pests': ['Corn Borers', 'Cutworms'],
        'diseases': ['Rust', 'Leaf Spot']
    },
    'Sugarcane': {
        'temperature_range': (20, 30),
        'rainfall_range': (750, 1200),
        'ph_range': (6.5, 7.5),
        'seed_rate': 5000,  # Sets/ha
        'sowing_time': 'February-April',
        'irrigation_schedule': [30, 60, 90, 120],
        'maturity_period': 365,
        'moisture_level': 60,
        'pests': ['Borers', 'Scales'],
        'diseases': ['Red Rot', 'Smut']
    },
    'Cotton': {
        'temperature_range': (21, 30),
        'rainfall_range': (500, 1000),
        'ph_range': (6.0, 7.5),
        'seed_rate': 15,
        'sowing_time': 'April-May',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 180,
        'moisture_level': 55,
        'pests': ['Bollworms', 'Aphids'],
        'diseases': ['Wilt', 'Leaf Curl Virus']
    },
    'Paddy': {
        'temperature_range': (20, 35),
        'rainfall_range': (1250, 2000),
        'ph_range': (5.0, 7.5),
        'seed_rate': 25,
        'sowing_time': 'May-June',
        'irrigation_schedule': [15, 30, 60],
        'maturity_period': 120,
        'moisture_level': 70,
        'pests': ['Gall Midges', 'Stemborers'],
        'diseases': ['Blast', 'Brown Spot']
    },
    'Groundnut': {
        'temperature_range': (25, 30),
        'rainfall_range': (500, 750),
        'ph_range': (6.0, 7.0),
        'seed_rate': 120,
        'sowing_time': 'June-July',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 120,
        'moisture_level': 50,
        'pests': ['Leaf Miners', 'Thrips'],
        'diseases': ['Crown Rot', 'Wilt']
    },
    'Mustard': {
        'temperature_range': (10, 25),
        'rainfall_range': (300, 400),
        'ph_range': (6.0, 7.5),
        'seed_rate': 5,
        'sowing_time': 'October-November',
        'irrigation_schedule': [15, 30, 60],
        'maturity_period': 100,
        'moisture_level': 55,
        'pests': ['Aphids', 'Cabbage Worms'],
        'diseases': ['Downy Mildew', 'Alternaria Blight']
    },
    'Soybean': {
        'temperature_range': (20, 30),
        'rainfall_range': (500, 750),
        'ph_range': (6.0, 7.0),
        'seed_rate': 80,
        'sowing_time': 'June-July',
        'irrigation_schedule': [20, 40, 80],
        'maturity_period': 100,
        'moisture_level': 60,
        'pests': ['Leaf Miners', 'Beetles'],
        'diseases': ['Yellow Mosaic', 'Rust']
    },
    'Chickpea': {
        'temperature_range': (18, 25),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 7.0),
        'seed_rate': 75,
        'sowing_time': 'October-November',
        'irrigation_schedule': [25, 50, 75],
        'maturity_period': 110,
        'moisture_level': 55,
        'pests': ['Pod Borers', 'Beetles'],
        'diseases': ['Wilt', 'Blight']
    },
    # Add more crops as needed...
    'Barley': {
        'temperature_range': (12, 25),
        'rainfall_range': (400, 700),
        'ph_range': (6.0, 7.5),
        'seed_rate': 100,
        'sowing_time': 'October-November',
        'irrigation_schedule': [25, 50],
        'maturity_period': 120,
        'moisture_level': 60,
        'pests': ['Aphids', 'Thrips'],
        'diseases': ['Rust', 'Leaf Blight']
    },
    'Banana': {
        'temperature_range': (20, 30),
        'rainfall_range': (1000, 2500),
        'ph_range': (6.0, 7.0),
        'seed_rate': None,  # Propagated via suckers
        'sowing_time': 'Year-round',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 365,
        'moisture_level': 75,
        'pests': ['Borers', 'Weevils'],
        'diseases': ['Panama Wilt', 'Sigatoka']
    },
    'Tomato': {
        'temperature_range': (15, 27),
        'rainfall_range': (600, 1200),
        'ph_range': (6.0, 7.5),
        'seed_rate': 2.5,
        'sowing_time': 'October-February',
        'irrigation_schedule': [7, 14, 28],
        'maturity_period': 90,
        'moisture_level': 60,
        'pests': ['Fruit Borers', 'Aphids'],
        'diseases': ['Blight', 'Mosaic Virus']
    },
    'Potato': {
        'temperature_range': (12, 18),
        'rainfall_range': (500, 800),
        'ph_range': (5.5, 6.5),
        'seed_rate': 3000,  # kg/ha
        'sowing_time': 'October-December',
        'irrigation_schedule': [15, 30, 60],
        'maturity_period': 120,
        'moisture_level': 55,
        'pests': ['Cutworms', 'Leaf Miners'],
        'diseases': ['Blight', 'Wilt']
    },
    'Mango': {
        'temperature_range': (24, 30),
        'rainfall_range': (1000, 1500),
        'ph_range': (5.5, 7.5),
        'seed_rate': None,  # Propagated via grafting
        'sowing_time': 'June-July',
        'irrigation_schedule': [30, 60, 120],
        'maturity_period': 365,
        'moisture_level': 50,
        'pests': ['Fruit Flies', 'Borers'],
        'diseases': ['Powdery Mildew', 'Anthracnose']
    },
    'Onion': {
        'temperature_range': (12, 30),
        'rainfall_range': (300, 500),
        'ph_range': (6.0, 7.0),
        'seed_rate': 8,
        'sowing_time': 'October-December',
        'irrigation_schedule': [15, 30, 60],
        'maturity_period': 120,
        'moisture_level': 60,
        'pests': ['Thrips', 'Cutworms'],
        'diseases': ['Downy Mildew', 'Stemphylium Blight']
    },
    'Chili': {
        'temperature_range': (20, 30),
        'rainfall_range': (600, 1200),
        'ph_range': (6.0, 7.0),
        'seed_rate': 2,
        'sowing_time': 'May-June',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 150,
        'moisture_level': 50,
        'pests': ['Aphids', 'Thrips'],
        'diseases': ['Anthracnose', 'Leaf Curl Virus']
    },
    'Carrot': {
        'temperature_range': (10, 20),
        'rainfall_range': (500, 800),
        'ph_range': (5.5, 6.8),
        'seed_rate': 4,
        'sowing_time': 'October-November',
        'irrigation_schedule': [10, 30, 60],
        'maturity_period': 90,
        'moisture_level': 55,
        'pests': ['Aphids', 'Leafhoppers'],
        'diseases': ['Root Rot', 'Cercospora Leaf Spot']
    },
    'Apple': {
        'temperature_range': (0, 24),
        'rainfall_range': (800, 1500),
        'ph_range': (6.0, 7.0),
        'seed_rate': None,  # Grafted saplings
        'sowing_time': 'Dormant Season',
        'irrigation_schedule': [30, 60, 120],
        'maturity_period': 365,
        'moisture_level': 60,
        'pests': ['Aphids', 'Codling Moths'],
        'diseases': ['Scab', 'Fire Blight']
    },
    'Peas': {
        'temperature_range': (10, 25),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.0),
        'seed_rate': 100,
        'sowing_time': 'October-December',
        'irrigation_schedule': [15, 30, 60],
        'maturity_period': 90,
        'moisture_level': 55,
        'pests': ['Aphids', 'Cutworms'],
        'diseases': ['Powdery Mildew', 'Rust']
    },
    'Cabbage': {
    'temperature_range': (15, 20),
    'rainfall_range': (500, 800),
    'ph_range': (6.0, 7.5),
    'seed_rate': 400,
    'sowing_time': 'September-November',
    'irrigation_schedule': [10, 20, 40],
    'maturity_period': 90,
    'moisture_level': 65,
    'pests': ['Diamondback Moth', 'Aphids'],
    'diseases': ['Black Rot', 'Downy Mildew']
},
'Cauliflower': {
    'temperature_range': (15, 25),
    'rainfall_range': (600, 1000),
    'ph_range': (6.5, 7.5),
    'seed_rate': 400,
    'sowing_time': 'September-October',
    'irrigation_schedule': [10, 25, 50],
    'maturity_period': 120,
    'moisture_level': 70,
    'pests': ['Cabbage Worms', 'Aphids'],
    'diseases': ['Black Rot', 'Clubroot']
},
'Groundnut': {
    'temperature_range': (20, 30),
    'rainfall_range': (500, 1250),
    'ph_range': (6.0, 7.0),
    'seed_rate': 80,  # kg/ha
    'sowing_time': 'June-July',
    'irrigation_schedule': [20, 40, 60],
    'maturity_period': 120,
    'moisture_level': 60,
    'pests': ['Leaf Miner', 'Aphids'],
    'diseases': ['Leaf Spot', 'Rust']
},
'Sugarcane': {
    'temperature_range': (20, 35),
    'rainfall_range': (1000, 2000),
    'ph_range': (6.5, 7.5),
    'seed_rate': None,  # Propagated via stem cuttings
    'sowing_time': 'October-November',
    'irrigation_schedule': [15, 45, 90],
    'maturity_period': 360,
    'moisture_level': 75,
    'pests': ['Stem Borers', 'White Grubs'],
    'diseases': ['Red Rot', 'Smut']
},
'Cotton': {
    'temperature_range': (21, 27),
    'rainfall_range': (700, 1200),
    'ph_range': (6.0, 7.5),
    'seed_rate': 15,
    'sowing_time': 'June-July',
    'irrigation_schedule': [15, 30, 60],
    'maturity_period': 180,
    'moisture_level': 50,
    'pests': ['Bollworm', 'Aphids'],
    'diseases': ['Leaf Curl Virus', 'Wilt']
},
'Wheat': {
    'temperature_range': (12, 25),
    'rainfall_range': (400, 600),
    'ph_range': (6.0, 7.5),
    'seed_rate': 120,
    'sowing_time': 'November-December',
    'irrigation_schedule': [20, 40, 70],
    'maturity_period': 120,
    'moisture_level': 55,
    'pests': ['Armyworms', 'Grasshoppers'],
    'diseases': ['Rust', 'Blight']
},
'Papaya': {
    'temperature_range': (22, 32),
    'rainfall_range': (1000, 2000),
    'ph_range': (5.5, 7.0),
    'seed_rate': None,  # Propagated via seeds
    'sowing_time': 'June-July',
    'irrigation_schedule': [30, 60, 90],
    'maturity_period': 180,
    'moisture_level': 65,
    'pests': ['Fruit Flies', 'Mealybugs'],
    'diseases': ['Mosaic Virus', 'Powdery Mildew']
},
'Pomegranate': {
    'temperature_range': (20, 35),
    'rainfall_range': (500, 750),
    'ph_range': (6.5, 7.5),
    'seed_rate': None,  # Propagated via cuttings
    'sowing_time': 'February-March',
    'irrigation_schedule': [30, 60, 120],
    'maturity_period': 210,
    'moisture_level': 50,
    'pests': ['Fruit Borers', 'Aphids'],
    'diseases': ['Leaf Spot', 'Wilt']
},
'Sunflower': {
    'temperature_range': (20, 30),
    'rainfall_range': (600, 800),
    'ph_range': (6.0, 7.5),
    'seed_rate': 8,
    'sowing_time': 'June-July',
    'irrigation_schedule': [15, 30, 45],
    'maturity_period': 100,
    'moisture_level': 55,
    'pests': ['Cutworms', 'Helicoverpa'],
    'diseases': ['Rust', 'Blight']
},
'Sorghum': {
    'temperature_range': (25, 35),
    'rainfall_range': (400, 750),
    'ph_range': (5.5, 7.5),
    'seed_rate': 10,
    'sowing_time': 'June-July',
    'irrigation_schedule': [15, 30, 45],
    'maturity_period': 110,
    'moisture_level': 50,
    'pests': ['Stem Borers', 'Shoot Flies'],
    'diseases': ['Smut', 'Anthracnose']
},
'Millet': {
    'temperature_range': (25, 35),
    'rainfall_range': (300, 600),
    'ph_range': (5.5, 7.5),
    'seed_rate': 20,
    'sowing_time': 'June-July',
    'irrigation_schedule': [15, 30, 60],
    'maturity_period': 90,
    'moisture_level': 50,
    'pests': ['Stem Borers', 'Shoot Flies'],
    'diseases': ['Blast', 'Downy Mildew']
},
'Spinach': {
    'temperature_range': (10, 20),
    'rainfall_range': (400, 600),
    'ph_range': (6.0, 7.0),
    'seed_rate': 30,
    'sowing_time': 'October-November',
    'irrigation_schedule': [7, 14, 28],
    'maturity_period': 45,
    'moisture_level': 60,
    'pests': ['Aphids', 'Leaf Miners'],
    'diseases': ['Downy Mildew', 'Leaf Spot']
},
'Mustard': {
    'temperature_range': (10, 25),
    'rainfall_range': (300, 400),
    'ph_range': (6.0, 7.5),
    'seed_rate': 5,
    'sowing_time': 'October-November',
    'irrigation_schedule': [20, 40, 60],
    'maturity_period': 120,
    'moisture_level': 50,
    'pests': ['Aphids', 'Sawflies'],
    'diseases': ['Alternaria Blight', 'White Rust']
},
'Guava': {
    'temperature_range': (23, 28),
    'rainfall_range': (1000, 2000),
    'ph_range': (5.5, 7.0),
    'seed_rate': None,  # Propagated via grafting
    'sowing_time': 'June-July',
    'irrigation_schedule': [30, 60, 90],
    'maturity_period': 180,
    'moisture_level': 60,
    'pests': ['Fruit Flies', 'Mealybugs'],
    'diseases': ['Wilt', 'Anthracnose']
},
'Okra': {
    'temperature_range': (20, 30),
    'rainfall_range': (500, 1000),
    'ph_range': (6.0, 7.5),
    'seed_rate': 20,
    'sowing_time': 'June-July',
    'irrigation_schedule': [7, 21, 35],
    'maturity_period': 60,
    'moisture_level': 55,
    'pests': ['Jassids', 'Fruit Borers'],
    'diseases': ['Powdery Mildew', 'Yellow Vein Mosaic']
},
'Lettuce': {
    'temperature_range': (12, 20),
    'rainfall_range': (400, 600),
    'ph_range': (6.0, 7.0),
    'seed_rate': 200,
    'sowing_time': 'October-November',
    'irrigation_schedule': [7, 14, 21],
    'maturity_period': 45,
    'moisture_level': 60,
    'pests': ['Aphids', 'Cutworms'],
    'diseases': ['Downy Mildew', 'Leaf Spot']
},
'Pumpkin': {
    'temperature_range': (18, 30),
    'rainfall_range': (500, 1200),
    'ph_range': (6.0, 7.5),
    'seed_rate': 4,
    'sowing_time': 'June-July',
    'irrigation_schedule': [15, 30, 45],
    'maturity_period': 90,
    'moisture_level': 65,
    'pests': ['Pumpkin Beetles', 'Fruit Borers'],
    'diseases': ['Powdery Mildew', 'Downy Mildew']
},
'Strawberry': {
    'temperature_range': (10, 20),
    'rainfall_range': (800, 1000),
    'ph_range': (5.5, 6.5),
    'seed_rate': None,  # Propagated via runners
    'sowing_time': 'October-November',
    'irrigation_schedule': [7, 14, 21],
    'maturity_period': 150,
    'moisture_level': 70,
    'pests': ['Aphids', 'Spider Mites'],
    'diseases': ['Gray Mold', 'Leaf Spot']
},
'Garlic': {
    'temperature_range': (12, 25),
    'rainfall_range': (300, 500),
    'ph_range': (6.0, 7.0),
    'seed_rate': 500,  # kg/ha
    'sowing_time': 'October-November',
    'irrigation_schedule': [15, 30, 60],
    'maturity_period': 150,
    'moisture_level': 60,
    'pests': ['Stem Borers', 'Thrips'],
    'diseases': ['Rust', 'White Rot']
},
'Watermelon': {
    'temperature_range': (22, 30),
    'rainfall_range': (400, 600),
    'ph_range': (6.0, 7.5),
    'seed_rate': 3,
    'sowing_time': 'January-March',
    'irrigation_schedule': [10, 30, 50],
    'maturity_period': 90,
    'moisture_level': 55,
    'pests': ['Fruit Flies', 'Aphids'],
    'diseases': ['Fusarium Wilt', 'Downy Mildew']
},
'Ginger': {
    'temperature_range': (19, 30),
    'rainfall_range': (1000, 2000),
    'ph_range': (6.0, 6.5),
    'seed_rate': 2000,  # kg/ha
    'sowing_time': 'April-May',
    'irrigation_schedule': [15, 45, 75],
    'maturity_period': 210,
    'moisture_level': 60,
    'pests': ['Shoot Borers', 'Rhizome Flies'],
    'diseases': ['Soft Rot', 'Leaf Spot']
},
'Sugarcane': {
    'temperature_range': (21, 35),
    'rainfall_range': (1000, 2000),
    'ph_range': (5.5, 7.5),
    'seed_rate': 5000,  # kg/ha
    'sowing_time': 'February-April',
    'irrigation_schedule': [15, 30, 45],
    'maturity_period': 365,
    'moisture_level': 65,
    'pests': ['Top Shoot Borers', 'Stem Borers'],
    'diseases': ['Red Rot', 'Smut']
},
'Pomegranate': {
    'temperature_range': (25, 35),
    'rainfall_range': (500, 750),
    'ph_range': (6.0, 7.5),
    'seed_rate': None,  # Propagated via cuttings
    'sowing_time': 'June-July',
    'irrigation_schedule': [20, 40, 60],
    'maturity_period': 180,
    'moisture_level': 50,
    'pests': ['Fruit Borers', 'Aphids'],
    'diseases': ['Bacterial Blight', 'Wilt']
},
'Corn': {
    'temperature_range': (18, 27),
    'rainfall_range': (500, 750),
    'ph_range': (5.8, 7.0),
    'seed_rate': 20,  # kg/ha
    'sowing_time': 'June-July',
    'irrigation_schedule': [10, 30, 50],
    'maturity_period': 90,
    'moisture_level': 55,
    'pests': ['Corn Borers', 'Armyworms'],
    'diseases': ['Leaf Blight', 'Rust']
},
'Cabbage': {
    'temperature_range': (15, 20),
    'rainfall_range': (400, 600),
    'ph_range': (6.0, 7.0),
    'seed_rate': 500,  # g/ha
    'sowing_time': 'October-November',
    'irrigation_schedule': [10, 20, 40],
    'maturity_period': 90,
    'moisture_level': 65,
    'pests': ['Aphids', 'Diamondback Moths'],
    'diseases': ['Black Rot', 'Downy Mildew']
},
'Papaya': {
    'temperature_range': (25, 30),
    'rainfall_range': (1000, 2000),
    'ph_range': (6.0, 7.0),
    'seed_rate': None,  # Grown via seeds
    'sowing_time': 'June-July',
    'irrigation_schedule': [15, 30, 45],
    'maturity_period': 300,
    'moisture_level': 60,
    'pests': ['Fruit Flies', 'Aphids'],
    'diseases': ['Powdery Mildew', 'Anthracnose']
},
'Sunflower': {
    'temperature_range': (20, 25),
    'rainfall_range': (500, 700),
    'ph_range': (6.0, 7.5),
    'seed_rate': 10,  # kg/ha
    'sowing_time': 'January-March',
    'irrigation_schedule': [15, 30, 60],
    'maturity_period': 90,
    'moisture_level': 55,
    'pests': ['Aphids', 'Heliothis'],
    'diseases': ['Rust', 'Downy Mildew']
},
'Brinjal': {
    'temperature_range': (22, 32),
    'rainfall_range': (600, 1000),
    'ph_range': (6.0, 7.0),
    'seed_rate': 500,  # g/ha
    'sowing_time': 'June-July',
    'irrigation_schedule': [10, 20, 40],
    'maturity_period': 120,
    'moisture_level': 60,
    'pests': ['Fruit Borers', 'Jassids'],
    'diseases': ['Wilt', 'Anthracnose']
},
'Cauliflower': {
    'temperature_range': (15, 20),
    'rainfall_range': (400, 600),
    'ph_range': (6.0, 7.0),
    'seed_rate': 500,  # g/ha
    'sowing_time': 'October-November',
    'irrigation_schedule': [10, 20, 30],
    'maturity_period': 90,
    'moisture_level': 65,
    'pests': ['Aphids', 'Cabbage Worms'],
    'diseases': ['Black Rot', 'Downy Mildew']
},
'Beetroot': {
    'temperature_range': (15, 25),
    'rainfall_range': (500, 800),
    'ph_range': (6.0, 7.5),
    'seed_rate': 8,  # kg/ha
    'sowing_time': 'October-November',
    'irrigation_schedule': [15, 30, 45],
    'maturity_period': 90,
    'moisture_level': 55,
    'pests': ['Aphids', 'Beet Armyworms'],
    'diseases': ['Leaf Spot', 'Downy Mildew']
},
'Raspberry': {
    'temperature_range': (12, 24),
    'rainfall_range': (800, 1200),
    'ph_range': (5.5, 6.5),
    'seed_rate': None,  # Propagated via canes
    'sowing_time': 'Dormant Season',
    'irrigation_schedule': [20, 40, 60],
    'maturity_period': 365,
    'moisture_level': 70,
    'pests': ['Aphids', 'Spider Mites'],
    'diseases': ['Botrytis', 'Leaf Spot']
},
    'Spinach': {
        'temperature_range': (15, 25),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.0),
        'seed_rate': 30,
        'sowing_time': 'September-November',
        'irrigation_schedule': [10, 25, 50],
        'maturity_period': 50,
        'moisture_level': 65,
        'pests': ['Aphids', 'Leaf Miners'],
        'diseases': ['Downy Mildew', 'Leaf Spot']
    },
    'Lettuce': {
        'temperature_range': (15, 22),
        'rainfall_range': (400, 700),
        'ph_range': (6.0, 7.0),
        'seed_rate': 10,
        'sowing_time': 'September-November',
        'irrigation_schedule': [7, 14, 28],
        'maturity_period': 60,
        'moisture_level': 70,
        'pests': ['Aphids', 'Slugs'],
        'diseases': ['Downy Mildew', 'Leaf Blight']
    },
    'Beetroot': {
        'temperature_range': (15, 25),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.5),
        'seed_rate': 15,
        'sowing_time': 'September-November',
        'irrigation_schedule': [10, 25, 50],
        'maturity_period': 90,
        'moisture_level': 60,
        'pests': ['Leaf Miners', 'Aphids'],
        'diseases': ['Cercospora Leaf Spot', 'Downy Mildew']
    },
    'Radish': {
        'temperature_range': (10, 20),
        'rainfall_range': (300, 500),
        'ph_range': (6.0, 7.0),
        'seed_rate': 8,
        'sowing_time': 'October-November',
        'irrigation_schedule': [10, 20, 40],
        'maturity_period': 50,
        'moisture_level': 60,
        'pests': ['Aphids', 'Flea Beetles'],
        'diseases': ['Downy Mildew', 'Root Rot']
    },
    'Sweet Corn': {
        'temperature_range': (20, 30),
        'rainfall_range': (600, 1200),
        'ph_range': (6.0, 7.5),
        'seed_rate': 25,
        'sowing_time': 'April-May',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 100,
        'moisture_level': 60,
        'pests': ['Corn Borers', 'Armyworms'],
        'diseases': ['Rust', 'Gray Leaf Spot']
    },
    'Watermelon': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 2,
        'sowing_time': 'March-May',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 90,
        'moisture_level': 70,
        'pests': ['Aphids', 'Leaf Miners'],
        'diseases': ['Downy Mildew', 'Powdery Mildew']
    },
    'Pumpkin': {
        'temperature_range': (20, 30),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 7.5),
        'seed_rate': 4,
        'sowing_time': 'March-May',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 100,
        'moisture_level': 70,
        'pests': ['Aphids', 'Squash Bugs'],
        'diseases': ['Powdery Mildew', 'Downy Mildew']
    },
    'Zucchini': {
        'temperature_range': (20, 30),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 10,
        'sowing_time': 'March-May',
        'irrigation_schedule': [15, 30, 60],
        'maturity_period': 60,
        'moisture_level': 65,
        'pests': ['Aphids', 'Cucumber Beetles'],
        'diseases': ['Powdery Mildew', 'Blossom End Rot']
    },
    'Okra': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 1000),
        'ph_range': (6.0, 7.5),
        'seed_rate': 15,
        'sowing_time': 'March-April',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 60,
        'moisture_level': 50,
        'pests': ['Aphids', 'Jassids'],
        'diseases': ['Powdery Mildew', 'Yellow Vein Mosaic']
    },
    'Lemon': {
        'temperature_range': (25, 30),
        'rainfall_range': (1000, 1500),
        'ph_range': (5.5, 6.5),
        'seed_rate': None,  # Grafted saplings
        'sowing_time': 'Year-round',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 365,
        'moisture_level': 60,
        'pests': ['Aphids', 'Citrus Leafminer'],
        'diseases': ['Citrus Canker', 'Greening']
    },
    'Papaya': {
        'temperature_range': (25, 30),
        'rainfall_range': (1000, 1500),
        'ph_range': (5.5, 7.0),
        'seed_rate': None,  # Propagated via seeds or grafting
        'sowing_time': 'Year-round',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 365,
        'moisture_level': 70,
        'pests': ['Fruit Flies', 'Mealybugs'],
        'diseases': ['Powdery Mildew', 'Papaya Ringspot']
    },
        'Cabbage': {
        'temperature_range': (15, 20),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 8,
        'sowing_time': 'September-November',
        'irrigation_schedule': [10, 25, 50],
        'maturity_period': 90,
        'moisture_level': 65,
        'pests': ['Aphids', 'Cabbage Worms'],
        'diseases': ['Clubroot', 'Downy Mildew']
    },
    'Cauliflower': {
        'temperature_range': (15, 20),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.5),
        'seed_rate': 6,
        'sowing_time': 'September-November',
        'irrigation_schedule': [10, 25, 50],
        'maturity_period': 100,
        'moisture_level': 70,
        'pests': ['Aphids', 'Cabbage Moth'],
        'diseases': ['Black Rot', 'Downy Mildew']
    },
    'Carrot': {
        'temperature_range': (15, 20),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.0),
        'seed_rate': 6,
        'sowing_time': 'October-November',
        'irrigation_schedule': [10, 25, 50],
        'maturity_period': 80,
        'moisture_level': 60,
        'pests': ['Aphids', 'Carrot Fly'],
        'diseases': ['Alternaria Leaf Spot', 'Powdery Mildew']
    },
    'Broccoli': {
        'temperature_range': (15, 22),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.5),
        'seed_rate': 6,
        'sowing_time': 'September-November',
        'irrigation_schedule': [10, 25, 50],
        'maturity_period': 90,
        'moisture_level': 65,
        'pests': ['Cabbage Worms', 'Aphids'],
        'diseases': ['Downy Mildew', 'Black Rot']
    },
    'Asparagus': {
        'temperature_range': (18, 24),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 5,
        'sowing_time': 'Spring',
        'irrigation_schedule': [15, 30, 60],
        'maturity_period': 180,
        'moisture_level': 60,
        'pests': ['Asparagus Beetle', 'Aphids'],
        'diseases': ['Fusarium Wilt', 'Rust']
    },
    'Artichoke': {
        'temperature_range': (18, 25),
        'rainfall_range': (600, 900),
        'ph_range': (6.0, 7.5),
        'seed_rate': 5,
        'sowing_time': 'Spring',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 120,
        'moisture_level': 65,
        'pests': ['Aphids', 'Slugs'],
        'diseases': ['Powdery Mildew', 'Rust']
    },
    'Chili': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 10,
        'sowing_time': 'March-May',
        'irrigation_schedule': [15, 30, 60],
        'maturity_period': 120,
        'moisture_level': 50,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Blight', 'Powdery Mildew']
    },
    'Ginger': {
        'temperature_range': (20, 30),
        'rainfall_range': (1000, 2000),
        'ph_range': (5.5, 6.5),
        'seed_rate': 25,
        'sowing_time': 'February-March',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 270,
        'moisture_level': 70,
        'pests': ['Root Knot Nematode', 'Aphids'],
        'diseases': ['Rhizome Rot', 'Leaf Spot']
    },
    'Turmeric': {
        'temperature_range': (20, 30),
        'rainfall_range': (1000, 2500),
        'ph_range': (5.5, 7.0),
        'seed_rate': 25,
        'sowing_time': 'February-March',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 270,
        'moisture_level': 70,
        'pests': ['Root Aphids', 'White Grubs'],
        'diseases': ['Leaf Spot', 'Rhizome Rot']
    },
    'Cucumber': {
        'temperature_range': (20, 30),
        'rainfall_range': (500, 1000),
        'ph_range': (6.0, 7.0),
        'seed_rate': 10,
        'sowing_time': 'March-May',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 60,
        'moisture_level': 70,
        'pests': ['Aphids', 'Cucumber Beetles'],
        'diseases': ['Powdery Mildew', 'Downy Mildew']
    },
    'Bell Pepper': {
        'temperature_range': (20, 30),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 7.0),
        'seed_rate': 20,
        'sowing_time': 'March-May',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 90,
        'moisture_level': 65,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Powdery Mildew', 'Bacterial Wilt']
    },
    'Tomato': {
        'temperature_range': (20, 30),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 7.5),
        'seed_rate': 25,
        'sowing_time': 'March-May',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 80,
        'moisture_level': 60,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Blight', 'Leaf Spot']
    },
        'Peas': {
        'temperature_range': (10, 20),
        'rainfall_range': (500, 1000),
        'ph_range': (6.0, 7.0),
        'seed_rate': 80,
        'sowing_time': 'October-November',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 90,
        'moisture_level': 65,
        'pests': ['Aphids', 'Pea Weevils'],
        'diseases': ['Powdery Mildew', 'Pea Root Rot']
    },
    'Lettuce': {
        'temperature_range': (15, 22),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.0),
        'seed_rate': 5,
        'sowing_time': 'October-March',
        'irrigation_schedule': [10, 25, 50],
        'maturity_period': 60,
        'moisture_level': 70,
        'pests': ['Aphids', 'Slugs'],
        'diseases': ['Downy Mildew', 'Leaf Spot']
    },
    'Spinach': {
        'temperature_range': (10, 20),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.0),
        'seed_rate': 30,
        'sowing_time': 'September-November',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 40,
        'moisture_level': 75,
        'pests': ['Aphids', 'Leaf Miners'],
        'diseases': ['Downy Mildew', 'Rust']
    },
    'Mustard': {
        'temperature_range': (15, 20),
        'rainfall_range': (400, 700),
        'ph_range': (6.0, 7.5),
        'seed_rate': 5,
        'sowing_time': 'October-November',
        'irrigation_schedule': [10, 25, 50],
        'maturity_period': 90,
        'moisture_level': 60,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Alternaria Blight', 'Downy Mildew']
    },
    'Okra': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 8,
        'sowing_time': 'April-June',
        'irrigation_schedule': [15, 30, 60],
        'maturity_period': 60,
        'moisture_level': 65,
        'pests': ['Aphids', 'Fruit Flies'],
        'diseases': ['Powdery Mildew', 'Yellow Vein Mosaic']
    },
    'Radish': {
        'temperature_range': (10, 20),
        'rainfall_range': (300, 600),
        'ph_range': (6.0, 7.0),
        'seed_rate': 15,
        'sowing_time': 'September-November',
        'irrigation_schedule': [10, 20, 40],
        'maturity_period': 30,
        'moisture_level': 55,
        'pests': ['Aphids', 'Root Maggots'],
        'diseases': ['Downy Mildew', 'Root Rot']
    },
    'Sweet Corn': {
        'temperature_range': (20, 30),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 7.0),
        'seed_rate': 15,
        'sowing_time': 'March-April',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 120,
        'moisture_level': 60,
        'pests': ['Corn Borers', 'Aphids'],
        'diseases': ['Corn Leaf Blight', 'Rust']
    },
    'Coriander': {
        'temperature_range': (15, 30),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.0),
        'seed_rate': 5,
        'sowing_time': 'October-February',
        'irrigation_schedule': [10, 20, 50],
        'maturity_period': 60,
        'moisture_level': 60,
        'pests': ['Coriander Moth', 'Aphids'],
        'diseases': ['Coriander Rust', 'Leaf Blight']
    },
    'Fennel': {
        'temperature_range': (15, 20),
        'rainfall_range': (500, 700),
        'ph_range': (6.5, 7.5),
        'seed_rate': 7,
        'sowing_time': 'October-November',
        'irrigation_schedule': [10, 25, 50],
        'maturity_period': 120,
        'moisture_level': 60,
        'pests': ['Aphids', 'Cabbage Moth'],
        'diseases': ['Rust', 'Fusarium Wilt']
    },
    'Chickpea': {
        'temperature_range': (20, 30),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.5),
        'seed_rate': 100,
        'sowing_time': 'October-November',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 120,
        'moisture_level': 55,
        'pests': ['Aphids', 'Pod Borer'],
        'diseases': ['Ascochyta Blight', 'Fusarium Wilt']
    },
    'Lemon': {
        'temperature_range': (25, 30),
        'rainfall_range': (1000, 1500),
        'ph_range': (5.5, 6.5),
        'seed_rate': 10,
        'sowing_time': 'February-April',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 300,
        'moisture_level': 70,
        'pests': ['Citrus Canker', 'Aphids'],
        'diseases': ['Gummosis', 'Powdery Mildew']
    },
    'Papaya': {
        'temperature_range': (25, 35),
        'rainfall_range': (1000, 2000),
        'ph_range': (5.5, 7.0),
        'seed_rate': 5,
        'sowing_time': 'March-April',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 180,
        'moisture_level': 75,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Papaya Ringspot', 'Powdery Mildew']
    },
        'Carrot': {
        'temperature_range': (15, 20),
        'rainfall_range': (300, 600),
        'ph_range': (6.0, 6.8),
        'seed_rate': 15,
        'sowing_time': 'October-February',
        'irrigation_schedule': [10, 20, 40],
        'maturity_period': 90,
        'moisture_level': 60,
        'pests': ['Carrot Fly', 'Aphids'],
        'diseases': ['Leaf Spot', 'Fusarium Wilt']
    },
    'Tomato': {
        'temperature_range': (20, 30),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 6.8),
        'seed_rate': 25,
        'sowing_time': 'October-November',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 120,
        'moisture_level': 60,
        'pests': ['Whiteflies', 'Aphids'],
        'diseases': ['Early Blight', 'Late Blight']
    },
    'Cauliflower': {
        'temperature_range': (15, 20),
        'rainfall_range': (600, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 15,
        'sowing_time': 'October-November',
        'irrigation_schedule': [10, 30, 50],
        'maturity_period': 90,
        'moisture_level': 70,
        'pests': ['Cabbage Moth', 'Aphids'],
        'diseases': ['Downy Mildew', 'Black Rot']
    },
    'Broccoli': {
        'temperature_range': (18, 24),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.0),
        'seed_rate': 15,
        'sowing_time': 'October-November',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 85,
        'moisture_level': 70,
        'pests': ['Cabbage Worm', 'Aphids'],
        'diseases': ['Black Rot', 'Downy Mildew']
    },
    'Cucumber': {
        'temperature_range': (20, 30),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.0),
        'seed_rate': 15,
        'sowing_time': 'February-May',
        'irrigation_schedule': [10, 25, 50],
        'maturity_period': 60,
        'moisture_level': 65,
        'pests': ['Aphids', 'Cucumber Beetle'],
        'diseases': ['Powdery Mildew', 'Downy Mildew']
    },
    'Bell Pepper': {
        'temperature_range': (20, 30),
        'rainfall_range': (500, 700),
        'ph_range': (5.5, 6.5),
        'seed_rate': 30,
        'sowing_time': 'February-March',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 90,
        'moisture_level': 60,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Early Blight', 'Fusarium Wilt']
    },
    'Brussels Sprouts': {
        'temperature_range': (15, 20),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 7.5),
        'seed_rate': 10,
        'sowing_time': 'June-July',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 150,
        'moisture_level': 70,
        'pests': ['Aphids', 'Cabbage Moth'],
        'diseases': ['Downy Mildew', 'Black Leg']
    },
    'Zucchini': {
        'temperature_range': (20, 30),
        'rainfall_range': (500, 700),
        'ph_range': (6.0, 7.5),
        'seed_rate': 30,
        'sowing_time': 'March-April',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 60,
        'moisture_level': 60,
        'pests': ['Aphids', 'Squash Bugs'],
        'diseases': ['Powdery Mildew', 'Bacterial Wilt']
    },
    'Pumpkin': {
        'temperature_range': (20, 30),
        'rainfall_range': (800, 1200),
        'ph_range': (6.0, 7.0),
        'seed_rate': 5,
        'sowing_time': 'March-May',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 120,
        'moisture_level': 70,
        'pests': ['Squash Bugs', 'Cucumber Beetles'],
        'diseases': ['Powdery Mildew', 'Downy Mildew']
    },
    'Squash': {
        'temperature_range': (20, 30),
        'rainfall_range': (500, 700),
        'ph_range': (6.0, 7.0),
        'seed_rate': 25,
        'sowing_time': 'March-May',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 80,
        'moisture_level': 60,
        'pests': ['Squash Bugs', 'Aphids'],
        'diseases': ['Powdery Mildew', 'Bacterial Wilt']
    },
    'Ginger': {
        'temperature_range': (25, 30),
        'rainfall_range': (1500, 2000),
        'ph_range': (5.5, 6.5),
        'seed_rate': 50,
        'sowing_time': 'April-May',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 240,
        'moisture_level': 80,
        'pests': ['Shoot Borer', 'Root Grub'],
        'diseases': ['Rhizome Rot', 'Leaf Spot']
    },
    'Garlic': {
        'temperature_range': (15, 20),
        'rainfall_range': (400, 800),
        'ph_range': (6.0, 7.0),
        'seed_rate': 5,
        'sowing_time': 'October-November',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 180,
        'moisture_level': 60,
        'pests': ['Onion Fly', 'Aphids'],
        'diseases': ['White Rot', 'Rust']
    },
    'Onion': {
        'temperature_range': (15, 25),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 50,
        'sowing_time': 'October-November',
        'irrigation_schedule': [10, 25, 40],
        'maturity_period': 150,
        'moisture_level': 65,
        'pests': ['Onion Fly', 'Thrips'],
        'diseases': ['Downy Mildew', 'Neck Rot']
    },
    'Chili': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 1000),
        'ph_range': (6.0, 7.5),
        'seed_rate': 10,
        'sowing_time': 'February-April',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 120,
        'moisture_level': 60,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Powdery Mildew', 'Chili Leaf Curl Virus']
    },
    'Beetroot': {
        'temperature_range': (10, 20),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.0),
        'seed_rate': 10,
        'sowing_time': 'September-November',
        'irrigation_schedule': [10, 25, 40],
        'maturity_period': 90,
        'moisture_level': 60,
        'pests': ['Aphids', 'Leaf Miners'],
        'diseases': ['Powdery Mildew', 'Cercospora Leaf Spot']
    },
        'Spinach': {
        'temperature_range': (15, 25),
        'rainfall_range': (500, 800),
        'ph_range': (6.5, 7.5),
        'seed_rate': 10,
        'sowing_time': 'September-February',
        'irrigation_schedule': [10, 20, 40],
        'maturity_period': 50,
        'moisture_level': 70,
        'pests': ['Aphids', 'Leaf Miners'],
        'diseases': ['Downy Mildew', 'Powdery Mildew']
    },
    'Lettuce': {
        'temperature_range': (15, 20),
        'rainfall_range': (500, 700),
        'ph_range': (6.0, 7.0),
        'seed_rate': 20,
        'sowing_time': 'October-November',
        'irrigation_schedule': [10, 25, 40],
        'maturity_period': 60,
        'moisture_level': 60,
        'pests': ['Aphids', 'Slugs'],
        'diseases': ['Downy Mildew', 'Rust']
    },
    'Cabbage': {
        'temperature_range': (15, 20),
        'rainfall_range': (600, 800),
        'ph_range': (6.5, 7.5),
        'seed_rate': 15,
        'sowing_time': 'June-August',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 90,
        'moisture_level': 70,
        'pests': ['Aphids', 'Cabbage Moth'],
        'diseases': ['Black Rot', 'Downy Mildew']
    },
    'Kale': {
        'temperature_range': (15, 20),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 7.5),
        'seed_rate': 10,
        'sowing_time': 'June-September',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 60,
        'moisture_level': 70,
        'pests': ['Aphids', 'Cabbage Worm'],
        'diseases': ['Downy Mildew', 'Leaf Spot']
    },
    'Chard': {
        'temperature_range': (15, 25),
        'rainfall_range': (400, 700),
        'ph_range': (6.0, 7.0),
        'seed_rate': 10,
        'sowing_time': 'March-June',
        'irrigation_schedule': [10, 20, 30],
        'maturity_period': 60,
        'moisture_level': 70,
        'pests': ['Aphids', 'Leaf Miners'],
        'diseases': ['Downy Mildew', 'Root Rot']
    },
    'Arugula': {
        'temperature_range': (10, 20),
        'rainfall_range': (300, 600),
        'ph_range': (6.0, 7.5),
        'seed_rate': 10,
        'sowing_time': 'October-March',
        'irrigation_schedule': [10, 20, 30],
        'maturity_period': 30,
        'moisture_level': 60,
        'pests': ['Aphids', 'Flea Beetles'],
        'diseases': ['Downy Mildew', 'Powdery Mildew']
    },
    'Peas': {
        'temperature_range': (15, 25),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 60,
        'sowing_time': 'October-November',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 60,
        'moisture_level': 60,
        'pests': ['Pea Weevil', 'Aphids'],
        'diseases': ['Powdery Mildew', 'Downy Mildew']
    },
    'Radish': {
        'temperature_range': (15, 25),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.0),
        'seed_rate': 10,
        'sowing_time': 'October-February',
        'irrigation_schedule': [10, 20, 30],
        'maturity_period': 30,
        'moisture_level': 60,
        'pests': ['Aphids', 'Root Maggots'],
        'diseases': ['Downy Mildew', 'Root Rot']
    },
    'Chili Pepper': {
        'temperature_range': (25, 35),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 7.0),
        'seed_rate': 30,
        'sowing_time': 'February-April',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 120,
        'moisture_level': 60,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Powdery Mildew', 'Chili Leaf Curl Virus']
    },
    'Okra (Ladyfinger)': {
        'temperature_range': (25, 35),
        'rainfall_range': (400, 700),
        'ph_range': (6.0, 7.5),
        'seed_rate': 20,
        'sowing_time': 'March-May',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 90,
        'moisture_level': 60,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Powdery Mildew', 'Yellow Vein Mosaic']
    },
    'Sweet Corn': {
        'temperature_range': (18, 30),
        'rainfall_range': (500, 1000),
        'ph_range': (6.0, 6.8),
        'seed_rate': 25,
        'sowing_time': 'March-May',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 100,
        'moisture_level': 65,
        'pests': ['Corn Earworm', 'Aphids'],
        'diseases': ['Southern Leaf Blight', 'Rust']
    },
    'Watermelon': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 10,
        'sowing_time': 'February-April',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 90,
        'moisture_level': 70,
        'pests': ['Aphids', 'Cucumber Beetles'],
        'diseases': ['Powdery Mildew', 'Bacterial Wilt']
    },
    'Apple': {
        'temperature_range': (10, 20),
        'rainfall_range': (700, 1000),
        'ph_range': (6.0, 7.0),
        'seed_rate': 1000,  # for tree saplings
        'sowing_time': 'November-January',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 365,
        'moisture_level': 60,
        'pests': ['Codling Moth', 'Aphids'],
        'diseases': ['Apple Scab', 'Fire Blight']
    },
    'Banana': {
        'temperature_range': (20, 30),
        'rainfall_range': (1500, 2500),
        'ph_range': (5.5, 7.0),
        'seed_rate': 100,  # for sucker planting
        'sowing_time': 'Year-round',
        'irrigation_schedule': [50, 100, 150],
        'maturity_period': 365,
        'moisture_level': 80,
        'pests': ['Banana Weevil', 'Aphids'],
        'diseases': ['Panama Disease', 'Sigatoka']
    },
    'Papaya': {
        'temperature_range': (25, 35),
        'rainfall_range': (1000, 2000),
        'ph_range': (5.5, 6.5),
        'seed_rate': 10,  # for direct planting
        'sowing_time': 'Year-round',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 180,
        'moisture_level': 75,
        'pests': ['Whiteflies', 'Aphids'],
        'diseases': ['Papaya Ringspot', 'Leaf Spot']
    },
        'Tomato': {
        'temperature_range': (20, 30),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 6.8),
        'seed_rate': 20,
        'sowing_time': 'October-January',
        'irrigation_schedule': [10, 20, 30],
        'maturity_period': 70,
        'moisture_level': 60,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Blight', 'Leaf Spot']
    },
    'Cauliflower': {
        'temperature_range': (15, 20),
        'rainfall_range': (600, 800),
        'ph_range': (6.5, 7.5),
        'seed_rate': 15,
        'sowing_time': 'June-August',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 85,
        'moisture_level': 70,
        'pests': ['Aphids', 'Caterpillars'],
        'diseases': ['Black Rot', 'Downy Mildew']
    },
    'Brussels Sprouts': {
        'temperature_range': (15, 20),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 7.0),
        'seed_rate': 20,
        'sowing_time': 'June-August',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 100,
        'moisture_level': 70,
        'pests': ['Cabbage Worm', 'Aphids'],
        'diseases': ['Downy Mildew', 'White Rust']
    },
    'Zucchini': {
        'temperature_range': (20, 30),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 25,
        'sowing_time': 'March-May',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 60,
        'moisture_level': 70,
        'pests': ['Aphids', 'Cucumber Beetles'],
        'diseases': ['Powdery Mildew', 'Downy Mildew']
    },
    'Cucumber': {
        'temperature_range': (18, 30),
        'rainfall_range': (400, 700),
        'ph_range': (6.0, 6.5),
        'seed_rate': 25,
        'sowing_time': 'February-April',
        'irrigation_schedule': [15, 30, 50],
        'maturity_period': 60,
        'moisture_level': 75,
        'pests': ['Aphids', 'Cucumber Beetles'],
        'diseases': ['Powdery Mildew', 'Downy Mildew']
    },
    'Asparagus': {
        'temperature_range': (10, 20),
        'rainfall_range': (500, 800),
        'ph_range': (6.5, 7.5),
        'seed_rate': 5,
        'sowing_time': 'February-March',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 180,
        'moisture_level': 70,
        'pests': ['Aphids', 'Cutworms'],
        'diseases': ['Rust', 'Fusarium Wilt']
    },
    'Beetroot': {
        'temperature_range': (15, 25),
        'rainfall_range': (400, 700),
        'ph_range': (6.0, 7.0),
        'seed_rate': 20,
        'sowing_time': 'October-February',
        'irrigation_schedule': [10, 20, 40],
        'maturity_period': 60,
        'moisture_level': 70,
        'pests': ['Aphids', 'Root Maggots'],
        'diseases': ['Downy Mildew', 'Cercospora Leaf Spot']
    },
    'Carrot': {
        'temperature_range': (15, 25),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 6.8),
        'seed_rate': 8,
        'sowing_time': 'September-February',
        'irrigation_schedule': [10, 20, 30],
        'maturity_period': 70,
        'moisture_level': 60,
        'pests': ['Carrot Fly', 'Aphids'],
        'diseases': ['Alternaria Leaf Spot', 'Cavity Spot']
    },
    'Potato': {
        'temperature_range': (15, 20),
        'rainfall_range': (600, 800),
        'ph_range': (5.5, 6.5),
        'seed_rate': 30,
        'sowing_time': 'February-April',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 90,
        'moisture_level': 60,
        'pests': ['Potato Tuber Moth', 'Aphids'],
        'diseases': ['Late Blight', 'Early Blight']
    },
    'Eggplant': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 6.5),
        'seed_rate': 30,
        'sowing_time': 'February-April',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 80,
        'moisture_level': 70,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Early Blight', 'Verticillium Wilt']
    },
    'Ginger': {
        'temperature_range': (25, 35),
        'rainfall_range': (1500, 3000),
        'ph_range': (5.5, 6.5),
        'seed_rate': 30,  # for rhizomes
        'sowing_time': 'March-May',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 240,
        'moisture_level': 75,
        'pests': ['Root Knot Nematodes', 'Aphids'],
        'diseases': ['Rhizome Rot', 'Leaf Spot']
    },
    'Garlic': {
        'temperature_range': (10, 25),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.5),
        'seed_rate': 10,  # for cloves
        'sowing_time': 'October-November',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 180,
        'moisture_level': 60,
        'pests': ['Onion Fly', 'Thrips'],
        'diseases': ['White Rot', 'Downy Mildew']
    },
    'Lemon': {
        'temperature_range': (20, 30),
        'rainfall_range': (1000, 1500),
        'ph_range': (5.5, 6.5),
        'seed_rate': 10,  # for saplings
        'sowing_time': 'Year-round',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 365,
        'moisture_level': 70,
        'pests': ['Citrus Aphid', 'Mealybug'],
        'diseases': ['Citrus Canker', 'Root Rot']
    },
    'Pineapple': {
        'temperature_range': (20, 30),
        'rainfall_range': (1000, 1500),
        'ph_range': (4.5, 6.5),
        'seed_rate': 50,  # for crown planting
        'sowing_time': 'Year-round',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 365,
        'moisture_level': 75,
        'pests': ['Mealybugs', 'Scale Insects'],
        'diseases': ['Pineapple Disease', 'Top Shoot Borer']
    },
    'Mango': {
        'temperature_range': (25, 35),
        'rainfall_range': (1000, 2500),
        'ph_range': (5.5, 7.0),
        'seed_rate': 100,  # for grafted plants
        'sowing_time': 'Year-round',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 365,
        'moisture_level': 80,
        'pests': ['Mealybugs', 'Aphids'],
        'diseases': ['Anthracnose', 'Powdery Mildew']
    },
        'Spinach': {
        'temperature_range': (15, 20),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 20,
        'sowing_time': 'October-February',
        'irrigation_schedule': [10, 20, 30],
        'maturity_period': 45,
        'moisture_level': 65,
        'pests': ['Aphids', 'Leaf Miner'],
        'diseases': ['Downy Mildew', 'Powdery Mildew']
    },
    'Cabbage': {
        'temperature_range': (15, 20),
        'rainfall_range': (600, 800),
        'ph_range': (6.5, 7.5),
        'seed_rate': 15,
        'sowing_time': 'June-August',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 90,
        'moisture_level': 70,
        'pests': ['Aphids', 'Cabbage Worm'],
        'diseases': ['Black Rot', 'Downy Mildew']
    },
    'Sweet Corn': {
        'temperature_range': (18, 30),
        'rainfall_range': (600, 900),
        'ph_range': (5.5, 7.0),
        'seed_rate': 25,
        'sowing_time': 'February-April',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 90,
        'moisture_level': 75,
        'pests': ['Corn Borer', 'Cutworms'],
        'diseases': ['Leaf Blight', 'Rust']
    },
    'Peas': {
        'temperature_range': (10, 25),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.0),
        'seed_rate': 25,
        'sowing_time': 'October-November',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 60,
        'moisture_level': 65,
        'pests': ['Aphids', 'Pea Weevil'],
        'diseases': ['Powdery Mildew', 'Downy Mildew']
    },
    'Chili': {
        'temperature_range': (20, 35),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.5),
        'seed_rate': 15,
        'sowing_time': 'February-April',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 120,
        'moisture_level': 60,
        'pests': ['Whiteflies', 'Aphids'],
        'diseases': ['Powdery Mildew', 'Blight']
    },
    'Radish': {
        'temperature_range': (15, 25),
        'rainfall_range': (400, 600),
        'ph_range': (6.0, 7.0),
        'seed_rate': 15,
        'sowing_time': 'September-February',
        'irrigation_schedule': [10, 20, 30],
        'maturity_period': 30,
        'moisture_level': 70,
        'pests': ['Aphids', 'Root Maggots'],
        'diseases': ['Downy Mildew', 'Cercospora Leaf Spot']
    },
    'Okra (Lady Finger)': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 800),
        'ph_range': (6.0, 7.0),
        'seed_rate': 25,
        'sowing_time': 'March-May',
        'irrigation_schedule': [15, 30, 45],
        'maturity_period': 60,
        'moisture_level': 70,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Yellow Vein Mosaic', 'Powdery Mildew']
    },
    'Pumpkin': {
        'temperature_range': (20, 30),
        'rainfall_range': (600, 1000),
        'ph_range': (6.0, 6.5),
        'seed_rate': 30,
        'sowing_time': 'February-May',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 90,
        'moisture_level': 80,
        'pests': ['Squash Bugs', 'Cucumber Beetles'],
        'diseases': ['Powdery Mildew', 'Downy Mildew']
    },
    'Pigeon Pea (Tur):': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 1000),
        'ph_range': (6.0, 7.5),
        'seed_rate': 25,
        'sowing_time': 'June-August',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 150,
        'moisture_level': 70,
        'pests': ['Pod Borer', 'Aphids'],
        'diseases': ['Wilt', 'Powdery Mildew']
    },
    'Cantaloupe': {
        'temperature_range': (25, 35),
        'rainfall_range': (600, 900),
        'ph_range': (6.0, 7.5),
        'seed_rate': 25,
        'sowing_time': 'February-April',
        'irrigation_schedule': [20, 40, 60],
        'maturity_period': 75,
        'moisture_level': 80,
        'pests': ['Aphids', 'Cucumber Beetles'],
        'diseases': ['Powdery Mildew', 'Downy Mildew']
    },
    'Watermelon': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 1000),
        'ph_range': (6.0, 7.5),
        'seed_rate': 50,
        'sowing_time': 'February-April',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 90,
        'moisture_level': 75,
        'pests': ['Aphids', 'Whiteflies'],
        'diseases': ['Powdery Mildew', 'Blossom End Rot']
    },
    'Melon': {
        'temperature_range': (25, 35),
        'rainfall_range': (500, 700),
        'ph_range': (6.0, 7.0),
        'seed_rate': 20,
        'sowing_time': 'February-May',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 75,
        'moisture_level': 70,
        'pests': ['Aphids', 'Cucumber Beetles'],
        'diseases': ['Downy Mildew', 'Powdery Mildew']
    },
    'Papaya': {
        'temperature_range': (25, 35),
        'rainfall_range': (1000, 1500),
        'ph_range': (5.5, 6.5),
        'seed_rate': 10,  # for saplings
        'sowing_time': 'Year-round',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 180,
        'moisture_level': 75,
        'pests': ['Aphids', 'Mealybugs'],
        'diseases': ['Papaya Ring Spot Virus', 'Powdery Mildew']
    },
    'Apple': {
        'temperature_range': (10, 20),
        'rainfall_range': (700, 1200),
        'ph_range': (6.0, 7.0),
        'seed_rate': 100,  # for grafted plants
        'sowing_time': 'Year-round',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 180,
        'moisture_level': 70,
        'pests': ['Codling Moth', 'Aphids'],
        'diseases': ['Powdery Mildew', 'Fire Blight']
    },
    'Peach': {
        'temperature_range': (15, 25),
        'rainfall_range': (700, 1200),
        'ph_range': (6.0, 7.5),
        'seed_rate': 100,  # for grafted plants
        'sowing_time': 'Year-round',
        'irrigation_schedule': [30, 60, 90],
        'maturity_period': 150,
        'moisture_level': 70,
        'pests': ['Peach Tree Borer', 'Aphids'],
        'diseases': ['Powdery Mildew', 'Bacterial Spot']
    }

}

# Suggest crop based on inputs
def suggest_crop(weather_data, soil_data):
    suitable_crops = []
    for crop, data in crops_data.items():
        if (data['temperature_range'][0] <= weather_data['temperature'] <= data['temperature_range'][1] and
            data['rainfall_range'][0] <= weather_data['rainfall'] <= data['rainfall_range'][1] and
            data['ph_range'][0] <= soil_data['ph_level'] <= data['ph_range'][1]):
            suitable_crops.append(crop)
    return suitable_crops

# Cultivation process
def cultivate_crop(crop, sowing_date):
    data = crops_data[crop]
    print(f"\nCultivating {crop}:")
    print(f"Seed Rate: {data['seed_rate']} kg/ha")
    days_passed = 0
    while days_passed < data['maturity_period']:
        irrigation_simulation(days_passed, crop)
        days_passed += random.randint(1, 15)
    harvest_date = sowing_date + datetime.timedelta(days=data['maturity_period'])
    print(f"Expected harvest date: {harvest_date.strftime('%Y-%m-%d')}")

# Irrigation simulation
def irrigation_simulation(days, crop):
    if days in crops_data[crop]['irrigation_schedule']:
        print(f"Irrigation needed on day {days}")

# Main program
def main():
    print("Enter weather and soil details:")
    temperature = float(input("Temperature (°C): "))
    rainfall = float(input("Rainfall (mm): "))
    ph_level = float(input("Soil pH level: "))
    weather_data = {'temperature': temperature, 'rainfall': rainfall}
    soil_data = {'ph_level': ph_level}
    suitable_crops = suggest_crop(weather_data, soil_data)
    print(f"Suitable crops: {', '.join(suitable_crops)}")
    crop = input("Choose a crop to cultivate: ")
    cultivate_crop(crop, datetime.date.today())

main()