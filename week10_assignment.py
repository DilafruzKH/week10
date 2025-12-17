

def group_packages(shipment_list):
   new_dictionary = {}
   for package in shipment_list:
        if '|' in package:
           parts = package.split('|')
           city = parts[0]          
           package_id = parts[1]      
           weight = parts[2] 
           weight = float(weight)
           if city in new_dictionary:
            new_dictionary[city].append((package_id, weight))
           else:
            new_dictionary[city] = [(package_id, weight)]
    
    
   return new_dictionary
    
def calculate_truck_loads(shipping_dict):
    for city in shipping_dict:
        total = 0
        shipment_list = shipping_dict[city]

        for package_info in shipment_list:
            package_id = package_info[0]
            weight = package_info[1]
            weight = float(weight)
            total += weight

        print(f"Total weight for {city}: {total}")
        
         
shipment_list = [
    "New York|Box101|50",
    "Chicago|Box102|20",
    "New York|Box103|30",
    "Miami|Box104|15",
    "Chicago|Box105|45",
    "New York|Box106|10"
]  
a = (group_packages(shipment_list))
print(calculate_truck_loads(a))

           
           
           
           
           
           
    


    

