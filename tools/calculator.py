from errors import TransientToolError

recovery_attempts = 0

def calculator(a,b, operation):
    if operation =="add":
        return a + b
    
    elif operation == "subtract":
        return a - b
    

    elif operation == "multiply":
        return a * b
    
    elif operation == "divide":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        else:
            return a /b
    
    else:
        raise ValueError("Unsupported operation")

from errors import TransientToolError

def simulate_api_failure():
    raise TransientToolError("API temporarily unavailable")



def simulate_temporary_recovery():
    global recovery_attempts
    recovery_attempts += 1

    if recovery_attempts <= 2:
        raise TransientToolError("API temporarily unavailable")
    else:
        return "API response received"
    

if __name__ == "__main__":
    print(calculator(100, 4, "divide"))
    print(calculator(10, 2, "divide"))
