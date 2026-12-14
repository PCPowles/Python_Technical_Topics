# libraries_excercise.py

'''

import os

my_folder = os.getcwd()
print(f"Here are the files in {my_folder}:")

with os.scandir(my_folder) as folder:
    for item in folder:
        print(f"Item Name: {item.name}")

'''

# =======================================================================


import sys

arguments = sys.argv

print(f"We received the following arguments:")

for arg in arguments:
    print(f"Arguments: {arg}")

print(f"We are running on a {sys.platform} machine.")
