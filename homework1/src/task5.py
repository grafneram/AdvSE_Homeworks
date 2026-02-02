# task5.py

#  Create a list of your favorite books, including book titles and authors.
favorite_books = [
    {"title": "The Hunger Games", "author": "Suzanne Collins"},
    {"title": "Mistborn", "author": "Brandon Sanderson"},
    {"title": "Maze Runner", "author": "James Dashner"},
    {"title": "Percy Jackson", "author": "Rick Riordan"},
    {"title": "Cruel Prince", "author": "Holly Black"},
    {"title": "Pride and Prejudice", "author": "Jane Austen"}

]

#  Use list slicing to print the first three books in the list.
def first_n_books(n=3):
    return favorite_books[:n]

# Create a dictionary that represents a basic student database, including student names and their corresponding student IDs.
student_db = {
    "Ashley": 1,
    "Cooper": 2,
    "Lisa": 3,
    "Rob": 4,
    "Sue": 5,
}

# Function to get the student's ID by their name
def get_student_id(name):
    return student_db.get(name, None)

# Then Output first 3 to terminal
if __name__ == "__main__":
    print("First 3 books:", first_n_books())
    print("Student ID for Alice:", get_student_id("Alice"))