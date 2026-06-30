"""
============================================================
Program 2: Dual-Platform Analysis & Recommendation Engine
Project : Web Scraping and Sentiment Analysis of E-commerce
          Product Reviews
Author  : College Mini-Project
============================================================
"""

import json
import os

INPUT_FILE = "reviews.json"
OUTPUT_FILE = "sentiment_analytics.json"

def main():
    print("="*75)
    print("   NLP RATING ANALYSIS ENGINE: ISOLATED PLATFORM CHARTS PAYLOAD")
    print("="*75)

    if not os.path.exists(INPUT_FILE):
        print(f"[Error] Source file '{INPUT_FILE}' not found. Please run the scraper first.")
        return

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    processed_products = []
    
    # Initialize separate dictionary counters for clean frontend mapping
    platform_stats = {
        "Amazon": {"Positive": 0, "Neutral": 0, "Negative": 0, "Total": 0},
        "Flipkart": {"Positive": 0, "Neutral": 0, "Negative": 0, "Total": 0}
    }

    for item in data.get("results", []):
        name = item.get("scraped_model_name")
        url = item.get("product_url")
        price = item.get("price")
        website = item.get("website", "Amazon") # Fallback to Amazon if missing
        
        try:
            product_rating = float(item.get("overall_rating", 4.0))
        except (ValueError, TypeError):
            product_rating = 4.0
        
        # Mapping 1.0 - 5.0 Rating scale cleanly into Sentiment labels
        if product_rating >= 4.2:
            sentiment_label = "Positive"
        elif product_rating <= 3.8:
            sentiment_label = "Negative"
        else:
            sentiment_label = "Neutral"

        # Increment specific platform buckets natively
        if website in platform_stats:
            platform_stats[website][sentiment_label] += 1
            platform_stats[website]["Total"] += 1

        processed_products.append({
            "product_name": name,
            "price": price,
            "url": url,
            "website": website,
            "overall_rating": product_rating,
            "sentiment_label": sentiment_label
        })

    # Sort products to pick benchmarks
    sorted_products = sorted(processed_products, key=lambda x: x["overall_rating"])
    
    most_negative = sorted_products[0] if sorted_products else None
    most_positive = sorted_products[-1] if sorted_products else None
    
    # Locate a perfect mid-tier baseline product around 4.0 star rating
    most_neutral = min(processed_products, key=lambda x: abs(x["overall_rating"] - 4.0)) if processed_products else None

    # Assemble structured analytics tracking tree
    data["analytics_summary"] = {
        "total_items_evaluated": len(processed_products),
        "amazon_pie_chart_data": {
            "Positive": platform_stats["Amazon"]["Positive"],
            "Neutral": platform_stats["Amazon"]["Neutral"],
            "Negative": platform_stats["Amazon"]["Negative"],
            "Total_Items": platform_stats["Amazon"]["Total"]
        },
        "flipkart_pie_chart_data": {
            "Positive": platform_stats["Flipkart"]["Positive"],
            "Neutral": platform_stats["Flipkart"]["Neutral"],
            "Negative": platform_stats["Flipkart"]["Negative"],
            "Total_Items": platform_stats["Flipkart"]["Total"]
        },
        "recommendations": {
            "best_overall_product": {
                "name": most_positive["product_name"] if most_positive else "N/A",
                "price": most_positive["price"] if most_positive else "N/A",
                "url": most_positive["url"] if most_positive else "#",
                "rating": most_positive["overall_rating"] if most_positive else 0,
                "sentiment": "Positive"
            },
            "neutral_product": {
                "name": most_neutral["product_name"] if most_neutral else "N/A",
                "price": most_neutral["price"] if most_neutral else "N/A",
                "url": most_neutral["url"] if most_neutral else "#",
                "rating": most_neutral["overall_rating"] if most_neutral else 0,
                "sentiment": "Neutral"
            },
            "negative_product": {
                "name": most_negative["product_name"] if most_negative else "N/A",
                "price": most_negative["price"] if most_negative else "N/A",
                "url": most_negative["url"] if most_negative else "#",
                "rating": most_negative["overall_rating"] if most_negative else 0,
                "sentiment": "Negative"
            }
        }
    }

    # Save out file structure array
    with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
        json.dump(data, out, ensure_ascii=False, indent=4)

    print("\n" + "✔ "*15 + " CALCULATIONS COMPLETE " + "✔ "*15)
    print(f"Data stored successfully at: {os.path.abspath(OUTPUT_FILE)}")
    print("\n[Chart Summary Info]")
    print(f"-> Amazon Graph:   {data['analytics_summary']['amazon_pie_chart_data']}")
    print(f"-> Flipkart Graph: {data['analytics_summary']['flipkart_pie_chart_data']}")
    print("="*75)


if __name__ == "__main__":
    main()