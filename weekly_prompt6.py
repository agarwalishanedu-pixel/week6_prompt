# Weekly Prompt #6 Response:
# Question: How can you create a while loop and conditionally exit it?

"""

To begin, let’s look at what while loops are and understand how they work. 
A while loop, as the name says, is a loop of instructions. 
It is meant to repeat a set of instructions while a specific condition is true, and as soon as that condition is false, the loop stops. 
To create a while loop, you need a few basic things: an initial condition and a procedure inside the loop. 
The example below shows an example of the syntax.

Example:

    age = 16
    while age > = 16:
	    print(“You are eligible to get your license”)
	    age = age - 1

As the example above shows, the initial condition was that the age must be greater than or equal to 16. 
While that condition was true, the instructions within the loop will run. 
Furthermore, as the example shows, within the instructions, the age variable decreases in magnitude by 1 (making age = 15). 
Once this happens, the loop also returns to the beginning, and the initial condition is rechecked. 
However, this time it fails, and the loop is exited.

This example helps us see one mechanism of how to conditionally exit a loop. 
There are 2 main mechanisms to conditionally exit a while loop: either using a conditional variable or using the ‘break’ keyword. 
The example above shows the use of mechanism #1, and to use mechanism #2, you just have to write the keyword in any section you want, 
and once it reaches that instruction, the loop will exit.

"""