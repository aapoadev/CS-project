import pathlib
file_path = pathlib.Path("data.txt")
class Practice:
    def __init__(self, subject, times_practiced):
        self.subject = subject
        self.times_practiced = times_practiced

    def __str__(self):
        return f'{self.subject} {self.times_practiced}'

def read_times(file_path):
    practices_list = []
    try:
        with open(file_path, "r") as file:
            print("it works")
            for line in file:
                words = line.split()
                subject = words [0]
                hardness_of_work = words[1]
                times_practiced = words[2]
                practices_list.append(subject,hardness_of_work,times_practiced)
    except Exception as e:
        print("exception:", e)
    return practices_list



def make_report(practices_list):
    if not practices_list:
        print('sul on väärä data')

    if practices_list:
        print (f'you have done {Practice}')
   

read_times(file_path)
