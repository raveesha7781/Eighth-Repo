# 1st question
import mysql.connector
connection = mysql.connector.connect(
         host='127.0.0.1',
         port= 3306,
         database='airports',
         user='root',
         password='Raveesha7781@',
         autocommit=True
         )
cursor = connection.cursor()
icao = input("Enter ICAO airport code: ")
sql = "SELECT name, municipality FROM airport WHERE ident = %s"
cursor.execute(sql, (icao,))

result = cursor.fetchone()

if result:
    print("Airport name:", result[0])
    print("Town:", result[1])
else:
    print("No airport found with that ICAO code.")

# 2nd question
import mysql.connector

# Connect to database
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="airports"
)

cursor = db.cursor()

# Ask user for area code
country = input("Enter area code (eg: FI): ")

# SQL query
query = """
SELECT type, COUNT(*)
FROM airport
WHERE iso_country = %s
GROUP BY type
ORDER BY type;
"""

# Run query
cursor.execute(query, (country,))

# Get results
results = cursor.fetchall()

# Print output
print("\nAirports in", country, "by type:\n")

if results:
    for row in results:
        print(row[0], ":", row[1])
else:
    print("No airports found")

# Close connection
cursor.close()
db.close()


# 3rd question
import mysql.connector
from geopy.distance import geodesic

# Connect to database
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="airports"
)

cursor = db.cursor()

# Ask user for ICAO codes
icao1 = input("Enter first ICAO code: ")
icao2 = input("Enter second ICAO code: ")

# SQL query to get coordinates
query = """
SELECT latitude_deg, longitude_deg
FROM airport
WHERE ident = %s;
"""

# Get first airport coordinates
cursor.execute(query, (icao1,))
result1 = cursor.fetchone()

# Get second airport coordinates
cursor.execute(query, (icao2,))
result2 = cursor.fetchone()

# Check if both airports exist
if result1 is None or result2 is None:
    print("One or both ICAO codes not found.")
else:
    coord1 = (result1[0], result1[1])
    coord2 = (result2[0], result2[1])

    # Calculate distance
    distance_km = geodesic(coord1, coord2).kilometers

    print("\nDistance between airports:")
    print(round(distance_km, 2), "km")

# Close connection
cursor.close()
db.close()
