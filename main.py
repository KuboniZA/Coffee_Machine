MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

# TODO: 1. Print Report.
def print_report():
    return f"\nThe machine currently has:\n{resources['water']}ml water\n{resources['milk']}ml milk\n{resources['coffee']}g coffee\n"
    
    # print(f"\nThe machine currently has:\n{resources['water']}ml water\n{resources['milk']}ml milk\n{resources['coffee']}g coffee\n")
# print_report()

# TODO 2. Check that resources are sufficient.


# TODO 3. Process coins.


# TODO 4. Check that the treansaction was successful.

