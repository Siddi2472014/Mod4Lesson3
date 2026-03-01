country_code={'India': '+91', 'United States': '+1', 'United Kingdom': '+44', 'Australia': '+61', 'Canada': '+1', 'Singapore': '+65'}
print(f"The country code for India is {country_code.get('India',"not found")}")
print(f"The country code for germany is {country_code.get('Germany',"not found")}")