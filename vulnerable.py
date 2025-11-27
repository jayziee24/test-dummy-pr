# testing
def login(user, password):
    # BAD: Hardcoded Secret
    aws_key = "AKIA-1234567890" 
    
    # BAD: SQL Injection
    query = "SELECT * FROM users WHERE name = " + user
    
    # BAD: Infinite Loop / Complexity
    while True:
        print("Stuck")
