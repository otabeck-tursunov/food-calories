# # utils.py
# import tensorflow as tf
# import numpy as np
# from tensorflow.keras.preprocessing import image
#
# # Oldindan o‘qitilgan model (ImageNet asosida)
# MODEL = tf.keras.applications.MobileNetV3Large(weights="imagenet")
#
# # Kaloriya bazasi
# KCAL_DB = {
#     "pizza": 266,
#     "salad": 50,
#     "french_fries": 312,
#     "hamburger": 295,
#     "apple_pie": 237,
#     "spaghetti_bolognese": 160,
#     "fried_rice": 180,
#     "ice_cream": 207,
#     "donut": 250,
#     "hot_dog": 290,
#     "pancake": 227,
#     "omelette": 154,
#     "chicken_wings": 203,
#     "sandwich": 230,
#     "steak": 271,
#     "rice": 130,
#     "sushi": 145,
#     "bread": 265,
#     "taco": 226,
#     "soup": 75
# }
#
#
# def predict_food(image_path):
#     """Tasvirdan taom nomini va taxminiy kaloriya hisoblash"""
#     img = image.load_img(image_path, target_size=(224, 224))
#     img_array = image.img_to_array(img)
#     img_array = np.expand_dims(img_array, axis=0)
#     img_array = tf.keras.applications.mobilenet_v3.preprocess_input(img_array)
#
#     preds = MODEL.predict(img_array)
#     decoded = tf.keras.applications.mobilenet_v3.decode_predictions(preds, top=3)[0]
#
#     best_label = decoded[0][1]  # eng yuqori ehtimollikdagi label
#     kcal = KCAL_DB.get(best_label.lower(), 0)
#     return {"food": best_label, "kcal": kcal}

# utils.py
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import difflib

# Oldindan o‘qitilgan model (ImageNet asosida)
MODEL = tf.keras.applications.MobileNetV3Large(weights="imagenet")

# 🍽️ Katta kaloriya bazasi
KCAL_DB = {
    # 🍕 Fast food
    "pizza": 266,
    "hamburger": 295,
    "cheeseburger": 303,
    "hot_dog": 290,
    "french_fries": 312,
    "chicken_nuggets": 296,
    "chicken_wings": 203,
    "fried_chicken": 246,
    "sandwich": 230,
    "shawarma": 260,
    "taco": 226,
    "burrito": 238,
    "kebab": 250,
    "falafel": 333,
    "doner": 274,

    # 🍚 Asosiy taomlar
    "rice": 130,
    "fried_rice": 180,
    "steak": 271,
    "beefsteak": 275,
    "chicken_breast": 165,
    "lamb_chops": 282,
    "grilled_fish": 206,
    "salmon": 208,
    "tuna": 132,
    "shrimp": 99,
    "meatballs": 240,
    "spaghetti": 158,
    "spaghetti_bolognese": 160,
    "lasagna": 135,
    "macaroni": 150,
    "pasta_carbonara": 250,
    "sushi": 145,
    "ramen": 155,
    "dumplings": 225,
    "noodles": 138,
    "curry": 180,
    "biryani": 290,
    "risotto": 166,

    # 🥗 Salatlar
    "salad": 50,
    "greek_salad": 72,
    "caesar_salad": 190,
    "coleslaw": 150,
    "vegetable_salad": 40,
    "fruit_salad": 85,
    "hummus": 166,
    "guacamole": 160,
    "soup": 75,
    "chicken_soup": 90,
    "lentil_soup": 116,
    "miso_soup": 40,

    # 🍞 Non, nonushta
    "bread": 265,
    "toast": 270,
    "bagel": 250,
    "croissant": 406,
    "pancake": 227,
    "waffle": 291,
    "oatmeal": 68,
    "porridge": 71,
    "cereal": 379,
    "omelette": 154,
    "scrambled_eggs": 148,
    "boiled_egg": 155,
    "fried_egg": 196,
    "sausage": 301,
    "bacon": 541,

    # 🍰 Desertlar
    "ice_cream": 207,
    "chocolate": 546,
    "cake": 257,
    "cheesecake": 321,
    "donut": 250,
    "muffin": 305,
    "cupcake": 305,
    "apple_pie": 237,
    "brownie": 466,
    "pudding": 130,
    "cookies": 502,
    "biscuit": 430,
    "macaron": 440,
    "tiramisu": 240,
    "pie": 290,

    # 🥤 Ichimliklar
    "coffee": 2,
    "latte": 60,
    "cappuccino": 80,
    "tea": 1,
    "milk": 42,
    "milkshake": 112,
    "orange_juice": 45,
    "cola": 42,
    "lemonade": 40,
    "smoothie": 90,
    "hot_chocolate": 90,

    # 🥩 Mahsulotlar
    "beef": 250,
    "chicken": 239,
    "duck": 337,
    "turkey": 189,
    "fish": 206,
    "egg": 155,
    "tofu": 76,
    "tempeh": 192,

    # 🍎 Meva va sabzavotlar
    "apple": 52,
    "banana": 89,
    "orange": 43,
    "pear": 57,
    "grapes": 69,
    "watermelon": 30,
    "strawberry": 32,
    "blueberry": 57,
    "kiwi": 41,
    "pineapple": 50,
    "mango": 60,
    "avocado": 160,
    "carrot": 41,
    "potato": 77,
    "tomato": 18,
    "cucumber": 16,
    "onion": 40,
    "broccoli": 55,
    "mushroom": 22,
    "corn": 96,
    "peas": 81,

    # 🍛 Milliy (O‘zbekiston va Osiyo)
    "plov": 185,
    "somsa": 290,
    "manti": 240,
    "lagman": 160,
    "shashlik": 250,
    "qovurma": 245,
    "norin": 180,
    "mastava": 120,
    "osh": 185,
    "samsa": 290
}


# 🔍 Yordamchi funksiya: model chiqargan labelni bazadagi eng yaqin nomga moslash
def get_closest_food(label):
    candidates = list(KCAL_DB.keys())
    match = difflib.get_close_matches(label.lower(), candidates, n=1, cutoff=0.5)
    if match:
        return match[0]
    return None


# 🔮 Asosiy funksiya: rasmni tahlil qilib, taom nomi va kaloriya qaytaradi
def predict_food(image_path):
    """Tasvirdan taom nomini va taxminiy kaloriya hisoblash"""
    img = image.load_img(image_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = tf.keras.applications.mobilenet_v3.preprocess_input(img_array)

    preds = MODEL.predict(img_array)
    decoded = tf.keras.applications.mobilenet_v3.decode_predictions(preds, top=5)[0]

    # Eng yaqin topilgan labelni qidiramiz
    for _, label, score in decoded:
        closest = get_closest_food(label)
        if closest:
            kcal = KCAL_DB[closest]
            return {
                "food": closest,
                "kcal": kcal,
                "confidence": float(score)
            }

    # Agar hech biri topilmasa:
    best_label, best_conf = decoded[0][1], decoded[0][2]
    return {
        "food": best_label,
        "kcal": 0,
        "confidence": float(best_conf)
    }
