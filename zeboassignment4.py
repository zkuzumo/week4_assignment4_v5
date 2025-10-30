def calculate_sales_amount(meal_type, table_count, service_level):
    if meal_type=="breakfast":
        if service_level== "low":
            price=30
        elif service_level== "medium":
            price=45
        else:
            price=60
    elif meal_type=="lunch":
        if service_level=="low":
            price=40
        elif service_level=="medium":
            price=65
        else:
            price=90
    elif meal_type=="dinner":
        if service_level=="low":
            price=55
        elif service_level=="medium":
            price=85
        else:
            price=125
    else:
        return "Invalid meal type"
    return price*table_count
def calculate_efficiency_score(shift_years,standard_tables, served_tables):
    expected_tables=1000+(shift_years*100)
    table_capacity=expected_tables-standard_tables
    efficiency_percentage=(served_tables-standard_tables)/table_capacity*100
    return round(efficiency_percentage, 1)
def determine_service_rating(efficiency_percent):
    if efficiency_percent<50:
        return "Learning Stage"
    elif 50 <= efficiency_percent <60:
        return "Capable Stage"
    elif 60 <= efficiency_percent <70:
        return "Skilled Stage"
    elif 70 <= efficiency_percent <85:
        return "Accomplished Stage"
    else:
        return "Master Stage"
def calculate_tip_earnings(sales, tables, rating_bonus):
    base_tips= sales*0.05 + tables*2
    if rating_bonus=="Learning Stage":
        bonus_multiplier=0.5
    elif rating_bonus=="Capable Stage":
        bonus_multiplier=1.0
    elif rating_bonus=="Skilled Stage":
        bonus_multiplier=1.2
    elif rating_bonus=="Accomplished Stage":
        bonus_multiplier=1.5
    elif rating_bonus=="Master Stage":
        bonus_multiplier=1.8
    else:
        bonus_multiplier=1
    final_tips=base_tips*bonus_multiplier
    return round(final_tips, 1)
def requires_mentoring(service_weeks, total_tables, avg_efficiency):
    if service_weeks >= 6 and avg_efficiency < 50:
        return 'Yes'
    if total_tables < 100 and avg_efficiency < 60:
        return 'Yes'
    if service_weeks >= 4 and avg_efficiency < 40:
        return 'Yes'
    return 'No'


# Define a function generate_service_summary(server, meal_type, tables, service_level, shift_years, standard_tables, served_tables, service_weeks) that:
# Calls all necessary functions to calculate metrics
# Prints a formatted summary (no return value)
# Include all calculated values and recommendations
# Testing Inputs: Test your system with these service records:
def generate_service_summary(server, meal_type, tables, service_level, shift_years, standard_tables, served_tables, service_weeks):
    sales_amount=calculate_sales_amount(meal_type, tables, service_level)
    efficiency_percent=calculate_efficiency_score(shift_years, standard_tables, served_tables)  
    service_rating=determine_service_rating(efficiency_percent)
    final_tips=calculate_tip_earnings(sales_amount, tables, service_rating)
    needs_mentoring=requires_mentoring(service_weeks, tables, efficiency_percent)
    print('RESTAURANT SERVICE ANALYZER')
    print('========================================')
    print(f'Service Summary for: {server}')
    print('----------------------------------------')
    print(f'Meal Type: {meal_type}')
    print(f'Tables Served: {tables}')
    print(f'Service Level: {service_level}')
    print(f'Sales Amount: ${sales_amount}')
    print('Efficiency Analysis:')
    print(f'  Experience: {shift_years} years, Standard: {standard_tables}, Served Tables: {served_tables}')
    print(f'  Efficiency: {efficiency_percent}%')
    print(f'  Service Rating: {service_rating}')
    print(f'Tip Earnings: ${final_tips}')
    print(f'Service Weeks: {service_weeks}')
    print(f'Mentoring Required: {needs_mentoring}')

generate_service_summary('Quinn', 'dinner', 45 , 'high', 3, 800, 1150, 3)
