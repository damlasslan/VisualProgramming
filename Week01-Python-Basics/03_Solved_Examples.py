# %%
# 01 Rectangle
width = 4
height = 6
# Area is width times height.
print("Area:", width * height)

# %%
# 02 Approximate age
birth_year = 2007
# This ignores the birthday within the year.
print(2027 - birth_year)

# %%
# 03 Seconds to minutes
seconds = 145
# Whole minutes and remaining seconds.
print(seconds // 60, seconds % 60)

# %%
# 04 Temperature conversion
celsius = 25
# Multiply by 9/5 and add 32.
print(celsius * 9 / 5 + 32)

# %%
# 05 Data storage estimate
records = 500
bytes_per_record = 32
print("Bytes:", records * bytes_per_record)

# %%
# 06 Weighted score
midterm = 70
final = 85
# Example weights, not the official course grading.
print(midterm * 0.4 + final * 0.6)

# %%
# 07 Electricity cost
energy = float(input("Energy (kWh): "))
rate = float(input("TL per kWh: "))
print("Cost:", round(energy * rate, 2))

# %%
# 08 Sensor average
s1 = 22.0
s2 = 26.0
s3 = 24.0
print("Mean:", (s1 + s2 + s3) / 3)
