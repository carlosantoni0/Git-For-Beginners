from utils.calculator import add_nums, divide_nums, subtract_nums, power, multiply_nums 



if __name__ == "__main__":  
    result = add_nums(5, 3)
    print(f"The sum is: {result}")
    try:
        result = divide_nums(10, 0)
        print(f"The division result is: {result}")
    except ValueError as e:
        print(e)
        
    print(subtract_nums(5, 3))
    print(power(2, 4))
    print(multiply_nums(3, 4))
