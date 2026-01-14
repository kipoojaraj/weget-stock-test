import json
import re
from brands import BRANDS

# -----------------------------
# CLEAN PRODUCT NAME
# -----------------------------
def clean_name(name):
    name = name.lower()

    # remove price text
    name = re.sub(r"pmp\s*£?\d+(\.\d+)?", "", name)
    name = re.sub(r"pm\s*£?\d+(\.\d+)?", "", name)
    name = re.sub(r"£\d+(\.\d+)?", "", name)

    # standardize units
    name = re.sub(r"(\d+)\s?(grams|gram|g)", r"\1g", name)
    name = re.sub(r"(\d+)\s?(ml|millilitre|millilitres)", r"\1ml", name)

    # remove unnecessary words
    remove_words = ["can", "bottle", "bar", "pack", "tin"]
    for word in remove_words:
        name = name.replace(word, "")

    # clean spaces and casing
    name = " ".join(name.split())
    name = name.title()

    return name


# -----------------------------
# BRAND DETECTION
# -----------------------------
def detect_brand(name):
    for brand in BRANDS:
        if brand.lower() in name.lower():
            return brand
    return "Unknown"


# -----------------------------
# MULTIPACK DETECTION
# -----------------------------
def detect_multipack(name):
    match = re.search(r"(\d+)\s?[xX]", name)
    if match:
        return match.group(1)
    return None


# -----------------------------
# SLUG GENERATION
# -----------------------------
def slugify(name):
    slug = name.lower()
    slug = re.sub(r"[^a-z0-9 ]", "", slug)
    slug = slug.replace(" ", "-")
    return slug


# -----------------------------
# MAIN SCRIPT
# -----------------------------
with open("products_raw.json", "r") as f:
    products = json.load(f)

cleaned_products = []

for product in products:
    original_name = product["name"]
    cleaned_name = clean_name(original_name)

    cleaned_products.append({
        "original_name": original_name,
        "cleaned_name": cleaned_name,
        "brand": detect_brand(cleaned_name),
        "multipack": detect_multipack(cleaned_name),
        "slug": slugify(cleaned_name)
    })

with open("products_cleaned.json", "w") as f:
    json.dump(cleaned_products, f, indent=2)

print("✅ Cleaned products saved to products_cleaned.json")
