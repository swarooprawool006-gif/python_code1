def find_greatest(a=10, b=20, c=80):
    if a>b and a>c:
        return f"{a} is the greatest"
    elif b>a and b>c:
        return f"{b} is the greatest"
    else:
        return f"{c}is the greatest"
    
        