#Collecting and Displaying data
from pyscript import display, document


def collecting_data(e):
    name = document.getElementById("Oscar").value
    age = document.getElementById("Barrientos").value
    school = document.getElementById("Panganiban").value
    

    multiline_strings = (f'''
    Good day! Mr. {name}.
    You are {age} years old.
    And you study at {school}. I hope you enjoy Python\'s world!'
''')

    print(multiline_strings)
    display(multiline_strings)

