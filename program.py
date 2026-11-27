class Practice:
    """One line of the data file: a subject practiced in one week."""

    def __init__(self, week, subject, hardness, times):
        self.week = week
        self.subject = subject
        self.hardness = hardness
        self.times = times

    def __str__(self):
        return f'{self.subject} {self.hardness} {self.times} times in week {self.week}'



def read_practices(file_name):
    """Reads the data file and returns a list of practiced stuff."""
    practices = []
    week = 0
    with open(file_name) as file:
        for line in file:
            words = line.split()
            if len(words) == 0:
                continue
            # a line "Week X" sets the week for the lines below it
            if words[0] == 'Week':
                week = int(words[1])
            else:
                times = int(words[-1])
                hardness = words[-2]
                subject = ' '.join(words[:-2])
                practices.append(Practice(week, subject, hardness, times))
    return practices


def total_per_subject(practices):
    """Adds up the times of each subject, returns [subject, total] pairs."""
    totals = []
    for practice in practices:
        for pair in totals:
            if pair[0] == practice.subject:
                pair[1] += practice.times
                break
        else:
            totals.append([practice.subject, practice.times])
    return totals




def sort_totals(totals):
    """Sorts the pairs in place, biggest total first (selection sort)."""
    for i in range(len(totals)):
        biggest = i
        for j in range(i + 1, len(totals)):
            if totals[j][1] > totals[biggest][1]:
                biggest = j
        totals[i], totals[biggest] = totals[biggest], totals[i]


def search_practices(practices, key):
    """Returns the practices whose subject starts with key."""
    results = []
    for practice in practices:
        if practice.subject.lower().startswith(key.lower()):
            results.append(practice)
    return results


practices = read_practices('data.txt')
totals = total_per_subject(practices)
sort_totals(totals)


def run():
    """Prints the ranking, then searches subjects until the user types quit."""
    print('Subjects, most practiced first:')
    for pair in totals:
        print(f'{pair[0]}: {pair[1]}')

    while True:
        key = input('Please give search key (say "quit" to quit): ')
        if key == 'quit':
            break
        found = search_practices(practices, key)
        if len(found) == 0:
            print('<key not found>')
        for practice in found:
            print(practice)

run()