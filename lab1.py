def myhello_world():
    print("Hello, World!") 

def input_output():
 # getting user input
 name= input("enter your name: ")
 age= int(input("enter your age: ")) 
 height= float(input("enter your height: "))  

 # output of the information shared by user  
 print(f"hello, {name}" )
 print(f"you are {age} years old")   
 print(f"you are {height} meters tall.")   


# running the functions
myhello_world()
input_output()