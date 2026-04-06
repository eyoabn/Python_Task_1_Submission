def get_maximum_value(num_list):
    """
    Loops through an array of numbers to manually identify the highest value
    without relying on Python's built-in max() function.
    """
    # Return None if the list has no items
    if len(num_list) == 0:  
        return None
        
    # Start by assuming the very first item is the biggest
    current_max = num_list[0]  
    
    # Check every item in the list one by one
    for item in num_list:
        if item > current_max:
            current_max = item  # Replace if we find something bigger
            
    return current_max

if __name__ == "__main__":
    test_array = [45, 12, 99, 3, 78, 22]
    highest = get_maximum_value(test_array)
    
    print(">>> Level 2: Find Maximum Value <<<")
    print(f"Input array: {test_array}")
    print(f"The highest value found is: {highest}")
