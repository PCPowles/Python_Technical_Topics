# file_excercise.py
# prac_lib_mod.py
# Practice: Libraries, modules
#

'''
def main():
    pass
    print(f"Test Print")



if __name__ =="__main__":
    main()

    '''

#===========================================================
'''
import json

def main():
    cities_file = open("cities.json")
    cities_data = json.load(cities_file)
    print(cities_data)

    print("Largest cities by population:")
    for index, entry in enumerate(cities_data):
        print(f"{index+1}: {entry['name']} - {entry['pop']}")


if __name__=="__main__":
    main()

    
'''
'''
                                                                                        
[{'name': 'New York', 'pop': 8550405}, {'name': 'Los Angeles', 'pop': 3971883}, {'name': 'Chicago', 'pop': 2720546}, {'name': 'Houston', 'pop': 2296224}, {'name': 'Philadelphia', 'pop': 1567442}]
Largest cities by population:
1: New York - 8550405
2: Los Angeles - 3971883
3: Chicago - 2720546
4: Houston - 2296224
5: Philadelphia - 1567442
    
'''



#===========================================================
'''
One more thing to clean up - using the open() keyword on its own is frowned upon, 
because it won’t automatically close any resources you might open. 
Even if you call the close() keyword yourself, there’s no guarantee your program won’t crash, 
leaving important resources dangling. It’s safer to open files inside a context using the with keyword. 
Once your code exits the scope of the context, your file is automatically closed. 
Note: our reading and formatting code has shifted to the right because of the change in scope.

'''
'''
import json

def main():
    with open("cities.json") as cities_file:
        cities_data = json.load(cities_file)

        print("Largest U.S. Cities by Population:")
        for index, entry in enumerate(cities_data):
            print(f"{index + 1 }: {entry['name']} - {entry['pop']}")

        print("The file is now closed.")

if __name__=="__main__":
    main()

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
'''
'''
                                                                                     
[{'name': 'New York', 'pop': 8550405}, {'name': 'Los Angeles', 'pop': 3971883}, {'name': 'Chicago', 'pop': 2720546}, {'name': 'Houston', 'pop': 2296224}, {'name': 'Philadelphia', 'pop': 1567442}]
Largest cities by population:
1: New York - 8550405
2: Los Angeles - 3971883
3: Chicago - 2720546
4: Houston - 2296224
5: Philadelphia - 1567442

'''  

import json

def main():
    with open("cities.json") as cities_file:
        try: 
            cities_data = json.load(cities_file)
            print("Largest US Cities: ")
            for index, entry in enumerate(cities_data):
                print(f"{index + 1}: {entry['name']} - {entry['pop']}")

        except json.decoder.JSONDecodeError as error:
            print("Error decoding JSON file")
            print(f"\t {error}")

    print("The file is now closed.")

if __name__=="__main__":
    main()











