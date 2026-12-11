#Jeffrey Almendarez
#cmp131
#week 11
#LAB1
# Assignment: Text File Operations
#DATE 12/11/2026


FILE_NAME = "my_file_text"
def main():
    print("=== TEXT FILE OPERATION PROGRAM") #Displaying out our title name
    #Getting our original content
    original = input("Enter a content:")
    #WIRITNG our original content to our file since our w mode creates the files and replaces it.
    with open(FILE_NAME, "w") as file:
        file.write(original + "\n")
    #Reading and displaying our file where "r" only reads our file and no changes happen
    with open(FILE_NAME, "r") as file:
        print("\nORIGINAL FILE CONTENT:")
        print(file.read())
    #GETTING MORE CONTENT
    extra = input("Enter any additional file:")
    #Appending our additonal file content, where "a" introduces us to adding more to our file at the end without doing anything to our original
    with open (FILE_NAME, "a") as file:
        file.write(extra + "\n")
#rEADING AND DISPLAYING THE ADDITONAL DATA
    with open (FILE_NAME, "r") as file:
        print("\n Updated content file:")
        print(file.read())
        #Display a completetion message
        print("File opertation done")


main()