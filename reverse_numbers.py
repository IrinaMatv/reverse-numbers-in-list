def reverse_number_in_list(number_list):
    """
    Reverses each number in the input list. 
    If a number has trailing zeros, they are removed before reversing.
    
    Example:
        Input: [13, 45, 690, 57]
        Output: [31, 54, 96, 75]
    """
    result = []
    for num in number_list:
        num_str = str(num).rstrip('0')  # Remove trailing zeros
        reversed_num = int(num_str[::-1])
        result.append(reversed_num)
    return result


if __name__ == "__main__":
    # Example usage
    number_list = [13, 45, 690, 57]
    print("Original list:", number_list)
    print("Reversed list:", reverse_number_in_list(number_list))