"""
Student Name: Annay Bains
Registration Number: 676771
CPF: CPF-1-3-3-1-0-16-12-10-5
Scenario: Library Fine Manager
K1: 16
K2: 12
K3: 10
AI Tools Used: Gemini 3.1 Pro and VSCode copoilot
"""

K1 = 16
K2 = 12
K3 = 10
STUDENT_ID = "676771"
FINGERPRINT = "CPF-1-3-3-1-0-16-12-10-5"
DATA_FILE = f"data_{STUDENT_ID}.txt"

def is_valid_record(days_late, book_count):
    """Validates record based on rule V=3 for Library Fine."""
    # Reject if days_late > K1 or book_count > K3 + K2 (10 + 12 = 22)
    if days_late > K1 or book_count > (K3 + K2):
        return False
    return True

def calculate_fine(days_late, book_count):
    fine = (days_late * K2) + (book_count * K3)
    is_serious = fine > (K1 * 2)  # fine > 32
    return fine, is_serious

def generate_summary(raw_data):
    """Generates summary statistics using a dictionary D=3."""
    summary = {
        'total_fine_amount': 0,
        'average_fine': 0,
        'serious_cases': 0,
        'highest_fine_id': None,
        'highest_fine_amount': -1
    }
    
    if not raw_data:
        return summary

    for record in raw_data:
        fine, is_serious = calculate_fine(record['days_late'], record['book_count'])
        summary['total_fine_amount'] += fine
        
        if is_serious:
            summary['serious_cases'] += 1
        
        if fine > summary['highest_fine_amount']:
            summary['highest_fine_amount'] = fine
            summary['highest_fine_id'] = record['id']
            
    summary['average_fine'] = summary['total_fine_amount'] / len(raw_data)
    return summary

def main():
    print("--- Library Fine Manager ---")
    
    # D=3 requirement: List for raw data
    raw_data_list = [] 
    valid_count = 0
    invalid_count = 0
    records_to_process = 5  # R=5 minimum
    
    print(f"Please enter at least {records_to_process} records.")
    print("Note: Provide at least two intentionally invalid records to satisfy the rubric.")
    print(f"(Invalid if days_late > {K1} or book_count > {K3 + K2})")
    
    # Interaction Mode I=1: capture records using input(), then save them
    while True:
        try:
            rec_id = input("\nEnter Record ID (or 'quit' to stop): ")
            if rec_id.lower() == 'quit':
                if (valid_count + invalid_count) >= records_to_process:
                    break
                else:
                    print(f"Please process at least {records_to_process} records before quitting.")
                    continue
            
            book_title = input("Enter Book Title: ")
            days_late = int(input("Enter Days Late: "))
            book_count = int(input("Enter Book Count: "))
            
            if is_valid_record(days_late, book_count):
                raw_data_list.append({
                    'id': rec_id,
                    'book_title': book_title,
                    'days_late': days_late,
                    'book_count': book_count
                })
                valid_count += 1
                
                with open(DATA_FILE, 'a') as f:
                    f.write(f"{rec_id},{book_title},{days_late},{book_count}\n")
                    
                print("-> Record accepted and saved.")
            else:
                invalid_count += 1
                print("-> Record rejected (Failed validation rule).")
                
        except ValueError:
            print("Invalid numeric input. Please try again.")

    summary_dict = generate_summary(raw_data_list)
    
    print("\n--- Processing Summary ---")
    print(f"Valid records processed: {valid_count}")
    print(f"Invalid records rejected: {invalid_count}")
    print(f"Total Fine Amount: {summary_dict['total_fine_amount']}")
    print(f"Average Fine: {summary_dict['average_fine']:.2f}")
    print(f"Number of Serious Cases: {summary_dict['serious_cases']}")
    print(f"ID with Highest Fine: {summary_dict['highest_fine_id']} (Amount: {summary_dict['highest_fine_amount']})")
    
    
    print(f"\nSTUDENT:{STUDENT_ID} | CPF:{FINGERPRINT}")

if __name__ == "__main__":
    with open(DATA_FILE, 'w') as initial_file:
        pass
    
    main()

'''
--- Debug Note (G=0) ---
Logic Error Prevented: When finding the ID with the highest fine in `generate_summary()`, initializing `highest_fine_amount` to 0 could cause a logical flaw if we were tracking values capable of being negative. While fines naturally calculate >= 0 here, it's safer practice to initialize the tracker to `-1` to ensure the first evaluated valid fine properly overrides the baseline tracker.

--- AI Use Declaration ---
Tool Used: Gemini 3.1 Pro
Prompt Examples:
1. "Calculate the CPF parameters for a=6, b=7, c=7, d=1, n=5, m=5 based on the provided rubric formulas and based on the ID number "676771" and My name "annay bains"."
2. "Write a Python function to evaluate library fine metrics using the formula fine = (days_late * 12) + (book_count * 10)."
Manually Verified: I manually verified the arithmetics for my Candidate Personalization Fingerprint and confirmed the specific V=3 validation rule constraints matched the assignment table before running the final script.

Tool Used: VSCode Copilot
No prompt was used for this tool as it was used for code completion and suggestions while writing the script. 
I reviewed all suggestions and only accepted those that aligned with the assignment requirements and my intended logic.
'''