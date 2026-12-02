DAYS_IN_WEEK: int = 7
delivery_day: int 
day = int(input("DAY: "))
if  (1 <= day <= 7):
        days_to_wait = int(input("DAYS TO WAIT: "))
        if (0 <= days_to_wait <= 7):
                delivery_day:int = (day + days_to_wait) 
                if delivery_day > DAYS_IN_WEEK:
                    delivery_day -= DAYS_IN_WEEK
                    assert 1 <= delivery_day <= DAYS_IN_WEEK
                    print("Delivery day is: ", delivery_day)
                    
        else:  
             print("Invalid input. Please enter a number between 0 and 7.")
             #days_to_wait = int(input("DAYS TO WAIT: "))      
else:
        print("Invalid input. Please enter a number between 1 and 7.")

