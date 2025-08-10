from run_python_file import run_python_file

def tests():
    print("===TEST 1===")
    print(run_python_file("calculator", "main.py"))
    print("")

    print("===TEST 2===")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("")

    print("===TEST 3===")
    print(run_python_file("calculator", "tests.py"))
    print("")
    
    print("===TEST 4===")
    print(run_python_file("calculator", "../main.py"))
    print("")
    
    print("===TEST 5===")
    print(run_python_file("calculator", "nonexistent.py"))



if __name__ == "__main__":
    tests()






