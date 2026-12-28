
	  
	   	print("MULTIPLICATION TABLE")

n = int(input("Enter an integer between 1 and 10 or 0 for exit :\n"))

while n != 0:
    if n < 1 or n > 10:
        n = int(input("Try again !! !!\n"))
        continue

    for counter in range(1, 11):
        result = counter * n
        print(f"{counter} x {n} = {result}")

    n = int(input("Enter an integer between 1 and 10 or 0 for exit :\n"))

print("Exit") 
	
		 
     
		 
	    
     
    
    
    	 
           
			
			
		 		   
              
             
       


 	 



