from reverse_numbers import reverse_number_in_list

def test_reverse_number_in_list():
    assert reverse_number_in_list([13, 45, 690, 57]) == [31, 54, 96, 75]
    assert reverse_number_in_list([10, 500, 7000]) == [1, 5, 7]
    assert reverse_number_in_list([101, 202, 303]) == [101, 202, 303]
    print("All tests passed!")

if __name__ == "__main__":
    test_reverse_number_in_list()