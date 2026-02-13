
import csv
import os
from datetime import datetime

# -------------------------------
# Function to Calculate CIBIL Score
# -------------------------------

def calculate_score(payment_history, credit_utilization, credit_history_length, credit_mix, inquiries):
    
    score = 300  # Base score
    
    # Payment History (35%)
    score += (payment_history / 100) * 350
    
    # Credit Utilization (30%) - lower is better
    score += ((100 - credit_utilization) / 100) * 300
    
    # Credit History Length (15%) - max 20 years
    score += (credit_history_length / 20) * 150
    
    # Credit Mix (10%)
    score += (credit_mix / 10) * 100
    
    # Credit Inquiries (10%) - fewer is better
    score += ((10 - inquiries) / 10) * 100
    
    return int(score)

# -------------------------------
# Function to Categorize Score
# -------------------------------

def get_category(score):
    if score >= 800:
        return "Excellent"
    elif score >= 750:
        return "Very Good"
    elif score >= 700:
        return "Good"
    elif score >= 650:
        return "Fair"
    else:
        return "Poor"

# -------------------------------
# Save Report to CSV
# -------------------------------

def save_report(data):
    file_exists = os.path.isfile("cibil_report.csv")

    with open("cibil_report.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        
        if not file_exists:
            writer.writerow(["Name", "Score", "Category", "Date"])
        
        writer.writerow(data)

# -------------------------------
# Main Program
# -------------------------------

def main():
    print("=================================")
    print("      🏦 CIBIL SCORE SYSTEM      ")
    print("=================================")
    
    name = input("Enter Your Name: ")
    
    payment_history = float(input("Payment History (0-100 %): "))
    credit_utilization = float(input("Credit Utilization (0-100 %): "))
    credit_history_length = float(input("Credit History Length (0-20 years): "))
    credit_mix = float(input("Credit Mix Score (0-10): "))
    inquiries = float(input("Recent Credit Inquiries (0-10): "))
    
    score = calculate_score(payment_history, credit_utilization,
                            credit_history_length, credit_mix, inquiries)
    
    category = get_category(score)
    
    print("\n📊 Your CIBIL Score:", score)
    print("📌 Score Category:", category)
    
    save_report([name, score, category,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
    
    print("✅ Report saved successfully!")

if __name__ == "__main__":
    main()