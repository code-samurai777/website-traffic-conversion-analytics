"""
Website Traffic Analysis - Phase 1: Dataset Generation
Generates a realistic 1000-row dummy dataset for an e-commerce website.
"""

import csv
import random
import os
from datetime import datetime, timedelta

random.seed(42)  # Reproducibility

# --- Configuration ---
NUM_ROWS = 1000
START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2025, 12, 31)

# Traffic sources with realistic distribution weights
TRAFFIC_SOURCES = {
    "google":        30,
    "facebook":      15,
    "instagram":     10,
    "direct":        12,
    "bing":           5,
    "twitter":        4,
    "email":          8,
    "youtube":        4,
    "linkedin":       3,
    "pinterest":      3,
    "tiktok":         3,
    "referral":       3,
}

# Medium mapped to source
SOURCE_MEDIUM_MAP = {
    "google":    ["organic", "cpc", "cpc"],
    "facebook":  ["cpc", "social", "social"],
    "instagram": ["social", "cpc"],
    "direct":    ["(none)"],
    "bing":      ["organic", "cpc"],
    "twitter":   ["social"],
    "email":     ["email"],
    "youtube":   ["social", "cpc"],
    "linkedin":  ["social", "cpc"],
    "pinterest": ["social"],
    "tiktok":    ["social", "cpc"],
    "referral":  ["referral"],
}

DEVICE_TYPES = {
    "mobile":  50,
    "desktop": 38,
    "tablet":  12,
}

# Countries with realistic e-commerce distribution
COUNTRIES = {
    "United States":   30,
    "United Kingdom":  12,
    "India":           10,
    "Canada":           8,
    "Germany":          6,
    "Australia":        5,
    "France":           5,
    "Brazil":           4,
    "Japan":            3,
    "Netherlands":      3,
    "Spain":            3,
    "Italy":            2,
    "Mexico":           2,
    "South Korea":      2,
    "Singapore":        2,
    "UAE":              1.5,
    "Sweden":           1.5,
}

# Landing pages for e-commerce
LANDING_PAGES = {
    "/":                          20,
    "/products":                  15,
    "/products/electronics":       8,
    "/products/clothing":          8,
    "/products/home-garden":       5,
    "/products/accessories":       4,
    "/sale":                       8,
    "/new-arrivals":               6,
    "/blog":                       5,
    "/blog/buying-guides":         3,
    "/blog/style-tips":            2,
    "/about":                      2,
    "/contact":                    2,
    "/cart":                        4,
    "/checkout":                   3,
    "/account/login":              3,
    "/gift-cards":                 2,
}


def weighted_choice(options_dict):
    """Select a random item based on weights."""
    items = list(options_dict.keys())
    weights = list(options_dict.values())
    return random.choices(items, weights=weights, k=1)[0]


def random_date(start, end):
    """Generate a random date between start and end."""
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)


def generate_sessions(source, device, landing_page):
    """Generate realistic session counts based on context."""
    base = random.randint(1, 80)

    # High-traffic sources get more sessions
    if source in ("google", "direct"):
        base = random.randint(10, 250)
    elif source in ("facebook", "email"):
        base = random.randint(5, 150)
    elif source in ("instagram", "tiktok"):
        base = random.randint(3, 100)

    # Homepage and sale pages tend to get more traffic
    if landing_page in ("/", "/sale", "/new-arrivals"):
        base = int(base * random.uniform(1.1, 1.5))

    # Desktop users sometimes have higher session counts
    if device == "desktop":
        base = int(base * random.uniform(0.9, 1.2))

    return max(1, base)


def generate_page_views(sessions, landing_page):
    """Page views are typically 1.5x to 5x the sessions."""
    if landing_page in ("/blog", "/blog/buying-guides", "/blog/style-tips"):
        multiplier = random.uniform(1.2, 2.5)
    elif landing_page in ("/products", "/products/electronics", "/products/clothing"):
        multiplier = random.uniform(2.0, 5.0)
    elif landing_page in ("/cart", "/checkout"):
        multiplier = random.uniform(1.5, 3.0)
    else:
        multiplier = random.uniform(1.5, 4.0)

    return max(sessions, int(sessions * multiplier))


def generate_bounce_rate(source, device, landing_page):
    """Generate realistic bounce rates (percentage)."""
    # Base bounce rate
    base = random.uniform(30, 70)

    # Blog pages have higher bounce rates
    if "blog" in landing_page:
        base = random.uniform(55, 85)
    # Product pages are moderate
    elif "products" in landing_page:
        base = random.uniform(30, 55)
    # Cart/checkout have low bounce rates
    elif landing_page in ("/cart", "/checkout"):
        base = random.uniform(15, 35)
    # Homepage is moderate
    elif landing_page == "/":
        base = random.uniform(35, 60)
    # Sale pages attract intent
    elif landing_page == "/sale":
        base = random.uniform(25, 50)

    # Paid traffic tends to have slightly higher bounce
    if source in ("facebook", "tiktok"):
        base += random.uniform(2, 8)

    # Mobile has slightly higher bounce rate
    if device == "mobile":
        base += random.uniform(2, 6)
    elif device == "tablet":
        base += random.uniform(1, 3)

    return round(min(95, max(10, base)), 2)


def generate_avg_session_duration(bounce_rate, landing_page):
    """Generate avg session duration in seconds, inversely related to bounce rate."""
    # Lower bounce → longer sessions
    base = random.uniform(40, 400)

    if bounce_rate < 30:
        base = random.uniform(180, 480)
    elif bounce_rate < 50:
        base = random.uniform(100, 350)
    elif bounce_rate < 70:
        base = random.uniform(50, 200)
    else:
        base = random.uniform(20, 120)

    # Product and blog pages keep users longer
    if "products" in landing_page:
        base *= random.uniform(1.1, 1.4)
    elif "blog" in landing_page:
        base *= random.uniform(1.2, 1.6)
    elif landing_page in ("/cart", "/checkout"):
        base *= random.uniform(1.3, 1.8)

    return round(max(5, base), 2)


def generate_conversions(sessions, bounce_rate, landing_page, source):
    """Generate realistic conversion counts."""
    # Base conversion rate varies by context
    if landing_page in ("/cart", "/checkout"):
        conv_rate = random.uniform(0.10, 0.35)
    elif landing_page == "/sale":
        conv_rate = random.uniform(0.03, 0.10)
    elif "products" in landing_page:
        conv_rate = random.uniform(0.015, 0.06)
    elif landing_page in ("/", "/new-arrivals"):
        conv_rate = random.uniform(0.01, 0.04)
    else:
        conv_rate = random.uniform(0.005, 0.025)

    # Higher bounce rate reduces conversions
    if bounce_rate > 60:
        conv_rate *= 0.6
    elif bounce_rate > 45:
        conv_rate *= 0.8

    # Organic & email tend to convert better
    if source == "email":
        conv_rate *= random.uniform(1.2, 1.6)
    elif source == "google":
        conv_rate *= random.uniform(1.0, 1.3)

    conversions = int(sessions * conv_rate)
    return max(0, conversions)


def generate_revenue(conversions, landing_page):
    """Generate realistic revenue based on conversions."""
    if conversions == 0:
        return 0.0

    # Average order value varies by landing page
    if "electronics" in landing_page:
        avg_order = random.uniform(80, 350)
    elif "clothing" in landing_page:
        avg_order = random.uniform(40, 150)
    elif "accessories" in landing_page:
        avg_order = random.uniform(20, 80)
    elif "home-garden" in landing_page:
        avg_order = random.uniform(50, 200)
    elif landing_page == "/gift-cards":
        avg_order = random.uniform(25, 100)
    else:
        avg_order = random.uniform(35, 180)

    # Some variance per conversion
    total = sum(
        max(5, avg_order * random.uniform(0.5, 1.8))
        for _ in range(conversions)
    )
    return round(total, 2)


def generate_dataset():
    """Generate the full dataset."""
    rows = []

    for _ in range(NUM_ROWS):
        date = random_date(START_DATE, END_DATE).strftime("%Y-%m-%d")
        source = weighted_choice(TRAFFIC_SOURCES)
        medium = random.choice(SOURCE_MEDIUM_MAP[source])
        device = weighted_choice(DEVICE_TYPES)
        country = weighted_choice(COUNTRIES)
        landing_page = weighted_choice(LANDING_PAGES)

        sessions = generate_sessions(source, device, landing_page)
        page_views = generate_page_views(sessions, landing_page)
        bounce_rate = generate_bounce_rate(source, device, landing_page)
        avg_duration = generate_avg_session_duration(bounce_rate, landing_page)
        conversions = generate_conversions(sessions, bounce_rate, landing_page, source)
        revenue = generate_revenue(conversions, landing_page)

        rows.append({
            "date": date,
            "traffic_source": source,
            "medium": medium,
            "device_type": device,
            "country": country,
            "landing_page": landing_page,
            "sessions": sessions,
            "page_views": page_views,
            "bounce_rate": bounce_rate,
            "avg_session_duration": avg_duration,
            "conversions": conversions,
            "revenue": revenue,
        })

    return rows


def save_to_csv(rows, filepath):
    """Save rows to a CSV file."""
    fieldnames = [
        "date", "traffic_source", "medium", "device_type", "country",
        "landing_page", "sessions", "page_views", "bounce_rate",
        "avg_session_duration", "conversions", "revenue"
    ]

    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"✅ Dataset generated: {filepath}")
    print(f"   Rows: {len(rows)}")

    # Quick summary stats
    total_sessions = sum(r["sessions"] for r in rows)
    total_conversions = sum(r["conversions"] for r in rows)
    total_revenue = sum(r["revenue"] for r in rows)
    avg_bounce = sum(r["bounce_rate"] for r in rows) / len(rows)

    print(f"\n📊 Quick Summary:")
    print(f"   Total Sessions:    {total_sessions:,}")
    print(f"   Total Page Views:  {sum(r['page_views'] for r in rows):,}")
    print(f"   Avg Bounce Rate:   {avg_bounce:.2f}%")
    print(f"   Total Conversions: {total_conversions:,}")
    print(f"   Total Revenue:     ${total_revenue:,.2f}")
    print(f"   Overall Conv Rate: {(total_conversions/total_sessions*100):.2f}%")


if __name__ == "__main__":
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_path = os.path.join(project_root, "data", "raw", "website_traffic.csv")

    dataset = generate_dataset()
    save_to_csv(dataset, output_path)
