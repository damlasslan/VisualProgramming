# %%
# 01 Rectangle
width = 4  # rectangle width
height = 6  # rectangle height
# Area is width times height.
print("Area:", width * height)  # area = width x height

# %%
# 02 Approximate age
birth_year = 2007  # year of birth
# This ignores the birthday within the year.
print(2027 - birth_year)  # subtract to get the approximate age

# %%
# 03 Seconds to minutes
seconds = 145  # a duration in seconds
# Whole minutes and remaining seconds.
print(seconds // 60, seconds % 60)  # // gives whole minutes, % gives the seconds left over

# %%
# 04 Temperature conversion
celsius = 25  # temperature in Celsius
# Multiply by 9/5 and add 32.
print(celsius * 9 / 5 + 32)  # convert to Fahrenheit: C x 9/5 + 32

# %%
# 05 Data storage estimate
records = 500  # number of stored records
bytes_per_record = 32  # size of one record in bytes
print("Bytes:", records * bytes_per_record)  # total size = records x size of one record

# %%
# 06 Weighted score
midterm = 70  # midterm score
final = 85  # final score
# Example weights, not the official course grading.
print(midterm * 0.4 + final * 0.6)  # 40% of the midterm plus 60% of the final

# %%
# 07 Electricity cost
energy = float(input("Energy (kWh): "))  # read the energy use as a decimal number
rate = float(input("TL per kWh: "))  # read the price per kWh as a decimal number
print("Cost:", round(energy * rate, 2))  # cost = energy x price, rounded to 2 decimals

# %%
# 08 Sensor average
s1 = 22.0  # reading of sensor 1
s2 = 26.0  # reading of sensor 2
s3 = 24.0  # reading of sensor 3
print("Mean:", (s1 + s2 + s3) / 3)  # mean = sum of readings / number of readings
