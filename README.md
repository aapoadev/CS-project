Practice tracker

Target assessment level: 3

What the program does

The program reads data.txt, which tells how many times you have practiced
different subjects. It prints the subjects ranked by total practice times. After that the user can search for subjects: for each search key the program prints all practices whose subject starts with the key.

IMPORTANT!!
I have this problem that the program wont run properly if i click the run button on vscode so to 
get it to run succesfully i have to run it from the terminal. Im not sure if this problem is just
on my end, but if it doesn't work, try running it from terminal. 

Data format

data.txt

A line "Week X" starts a new week. Under it, each line is

1: subject 2: hardness 3: times

"subject" can be several words, "hardness" is one word and
"times" is an integer. Empty lines are ignored.

User input

Either "quit" (quits the program) or a search key (the beginning of a subject).
The search ignores upper/lower case.

Test case

With the supplied data.txt (3 weeks, 8 subjects) the program run looks like
this:

    Subjects, most practiced first:
    Guitar: 15
    Chess: 15
    Piano: 12
    Running: 9
    Drawing: 7
    Swimming: 5
    Cooking: 5
    Spanish: 5
    Please give search key ("quit" to quit): c
    Chess hard 6 times in week 1
    Chess hard 5 times in week 2
    Cooking chill 2 times in week 2
    Chess hard 4 times in week 3
    Cooking chill 3 times in week 3
    Please give search key (! to quit): sp
    Spanish hard 5 times in week 3
    Please give search key (! to quit): x
    <key not found>
    Please give search key (! to quit): !
