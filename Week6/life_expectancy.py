# The only thing that I added to this project was that I allowed the user to enter a country name to see that country's min, max, and average life expectancy
# across all years.
# Brandon Arroyo
# 10/09/2025



lowest_life_expectancy = float("inf")
lowest_country = ""
lowest_year = 0

highest_life_expectancy = float("-inf")
highest_country = ""
highest_year = 0

data = []

with open("life-expectancy.csv") as file:
  next(file)

  for line in file:
    parts = line.strip().split(",")

    country = parts[0]
    year = int(parts[2])
    life_expectancy = float(parts[3])

    data.append((country, year, life_expectancy))

    # Track overall min and max
    if life_expectancy < lowest_life_expectancy:
      lowest_life_expectancy = life_expectancy
      lowest_country = country
      lowest_year = year

    if life_expectancy > highest_life_expectancy:
      highest_life_expectancy = life_expectancy
      highest_country = country
      highest_year = year


# Display overall info
print(f"\nThe overall max life expectancy is: {highest_life_expectancy} from {highest_country} in {highest_year}")
print(f"The overall min life expectancy is: {lowest_life_expectancy} from {lowest_country} in {lowest_year}")



# Prompt user for a year
year_of_interest = int(input("\nEnter the year of interest: "))

# Track stats for that year
total = 0
count = 0
year_min = float("inf")
year_min_country = ""
year_max = float("-inf")
year_max_country = ""

for country, year, life_expectancy in data:
  if year == year_of_interest:
    total += life_expectancy
    count += 1

    if life_expectancy < year_min:
      year_min = life_expectancy
      year_min_country = country

    if life_expectancy > year_max:
      year_max = life_expectancy
      year_max_country = country


# Find average
if count > 0:
  average = total / count
  print(f"\nFor the year {year_of_interest}:")
  print(f"The average life expectancy across all countries was {average:.2f}")
  print(f"The max life expectancy was in {year_max_country} with {year_max}")
  print(f"The min life expectancy was in {year_min_country} with {year_min}")
else:
  print(f"No data found for the year {year_of_interest}.")



# Ask the user for a country and show stats for it
country_of_interest = input("\nEnter a country to analyze (or press Enter to skip): ").strip()

if country_of_interest != "":
  total_country = 0
  count_country = 0
  country_min = 9999.0
  country_max = -1.0

  for country, year, life_expectancy in data:
    if country.lower() == country_of_interest.lower():
      total_country += life_expectancy
      count_country += 1
      if life_expectancy < country_min:
        country_min = life_expectancy
      if life_expectancy > country_max:
        country_max = life_expectancy

  if count_country > 0:
    avg_country = total_country / count_country
    print(f"\nFor {country_of_interest}:")
    print(f"The average life expectancy across all years was {avg_country:.2f}")
    print(f"The minimum life expectancy was {country_min}")
    print(f"The maximum life expectancy was {country_max}")
else:
  print(f"No data found for country '{country_of_interest}'.")


