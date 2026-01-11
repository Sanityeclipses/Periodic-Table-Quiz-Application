import random


class Periodicsystem:
    """
    Attributes:
        atom: the short term of the atom
        weight: the weight of the atom
        atomnumber: the number one atom has
    """

    def __init__(self, atom, weight, atomnumber):
        """
        Creates an empty dictionary that we're gonna fill in atom and weight
        :param atom: The short term of the atom
        :param weight: The weight of the the atom
        :param atomnumber: the number one atom has
        """
        self.atom = atom         # atom is string
        self.weight = weight      # weight is float
        self.atomnumber = atomnumber   # atomnumber is integer


def read_atom_table():
    """
    After all the sorting works's done we insert these elements into class as atom, weight, atomnumber.
    Read the txt.file contained atomname & atomweight.
    We read line by line, strip with help of the space between and handle
    the 1:st index as weight when 2:nd atomname. We also add atomnumber now as the 3:rd index

    :return: period_dict
    """
    period_dict = {}               # and return a dict that we gonna use under the execute function later.
    f = open("askweight.txt", "r")
    text = f.readlines()
    atomnumber = 0
    for line in text:
        x = line.split(",")
        atom = str(x[0])
        weight = float(x[1])
        f.readline().count("\n")
        atomnumber += 1
        period_dict[atom] = Periodicsystem(atom, weight, atomnumber)
    f.close()
    return period_dict


def read_periodicsystem(in_file):
    """
    It begins here.  We read through the entire atom.txt and define atom & weight
    :param in_file: atom.txt
    :return: the atom for further usage
    """
    open_file = open(in_file, "r")
    the_atom = []
    done = False
    while not done:
        for line in open_file:
            x = line.split()
            atom = x[0]
            weight = float(x[1])
            mini_list = [atom, weight]
            the_atom.append(mini_list)
        return the_atom


def sort_periodicsystem(in_file):
    """
    then we sort the list according to the weights, the lightest comes first by implementing the algorithm
    "Bubble sort" for sorting
    :param in_file: atom.txt
    :return: sorted_atom for further usage
    """
    sorted_atom = read_periodicsystem(in_file)
    list_len = len(sorted_atom)
    for x in range(list_len):
        for y in range(list_len - x - 1):
            if sorted_atom[y][1] > sorted_atom[y + 1][1]:
                sorted_atom[y], sorted_atom[y + 1] = sorted_atom[y + 1], sorted_atom[y]
    return sorted_atom


def swap_periodicsystem(in_file):
    """
    now swap those atoms&weight which aren't sitting at the right position yet.
    :param in_file: atom.txt
    :return: swap_atom for further usage
    """
    swap_atom = sort_periodicsystem(in_file)
    swap_len = len(swap_atom)
    for x in range(swap_len):
        swap_atom[17], swap_atom[18] = swap_atom[18], swap_atom[17]         # number+1 symbolizes the index of the atom
        swap_atom[26], swap_atom[27] = swap_atom[27], swap_atom[26]
        swap_atom[51], swap_atom[52] = swap_atom[52], swap_atom[51]
        swap_atom[89], swap_atom[90] = swap_atom[90], swap_atom[89]
        swap_atom[91], swap_atom[92] = swap_atom[92], swap_atom[91]
    return swap_atom


def ask_atomweight(in_file, out_file):
    """
    Finally fill in everything into a fresh txt.file
    :param in_file: atom.txt
    :param out_file: askweight.txt
    :return:
    """
    list = swap_periodicsystem(in_file)
    open_file = open(out_file, "w")
    list_len = len(list)
    for x in range(list_len):
        open_file.write(str((list[x])[0]) + "," + str((list[x])[1]))
        open_file.write("\n")
    open_file.close()


ask_atomweight("atom.txt", "askweight.txt")      # it's enough to call only this function


def get_int_input(prompt_string):
    """
    capture the wrong input,reminds the user to only write integer
    :param prompt_string:  the string explaining what to input
    :return: the integer that was asked for
    """
    done = False
    while not done:
        try:
            integer = int(input(prompt_string))
        except ValueError:
            print("Please print an integer number!" + "\n")
        else:
            done = True
    return integer


def get_string_input(prompt_string):
    """
    capture the wrong input,reminds the user to only write string
    :param prompt_string: the string explaining what to input
    :return: the string that was asked for
    """
    done = False
    while not done:
        string = str(input(prompt_string))
        if string[0].isdigit() or string.isdigit():
            print("Please print the name of the atom, not any numbers!" + "\n")
        elif string.islower():
            print("The first letter must to be capitalized!" + "\n")
        else:
            done = True
    return string


def get_float_input(prompt_string):
    """
    reminds the user to only write float. However integer will be acceptable
    we don't use get_int_input since the function only accepts integer(not float)
    :param prompt_string: the string explaining what to input
    :return: the float that was asked for
    """
    done = False
    while not done:
        try:
            float_nr = float(input(prompt_string))
        except ValueError:
            print("Please print an float number!" + "\n")
        else:
            done = True
    return float_nr


def menu():                       # a starting menu with available options
    print("--------------Menu--------------")
    print("1 - Show all atoms")
    print("2 - Practice your knowledge of atomnumbers")
    print("3 - Practice your knowledge of atomnames, no hint!")
    print("4 - Practice your knowledge of atomweights")
    print("5 - Exit")


def menu_choice():   # this is inplemented into the execute function for choosing option
    choice = get_int_input("Please make a choice: ")
    return choice            # return the choice/option


def execute():          # 3 chances for answering a question. Wrong input-type doesnt count though ;)
    print("Welcome to this Q&A session for the periodic system!")
    print("----------------------------------")
    menu()
    choice = menu_choice()
    period_dict = read_atom_table()
    while choice != 5:

        if choice == 1:          # 1 - Show all atoms
            atom_list = []
            for atom in period_dict.keys():
                atom_list.append(atom)
            print(atom_list)

        elif choice == 2:        # 2 - Practice your knowledge of atomnumbers, answer is period_dict[atom].atomnumber
            chance = 3
            atom = random.choice(list(period_dict))
            number = get_int_input("Which atomnumber do u think atom " + atom + " has: " +
                                   str(period_dict[atom].atomnumber * 2) + ", " + str(period_dict[atom].atomnumber) +
                                   " or " + str(period_dict[atom].atomnumber + 1) + " ?")
            while number != period_dict[atom].atomnumber:
                chance -= 1
                if chance == 0:
                    print("Sorry the answer is " + str(period_dict[atom].atomnumber) + ".")
                    break
                else:
                    print("Not right, " + str(chance) + " chances left." + "\n")
                    number = get_int_input("Which atomnumber do u think atom " + atom + " has: " + str(
                        period_dict[atom].atomnumber * 2) + ", " + str(period_dict[atom].atomnumber) + " or " + str(
                        period_dict[atom].atomnumber + 1) + " ?")
            else:
                print("Correct!")

        elif choice == 3:          # 3 - Practice your knowledge of atomnames, answer is random.choice(list(period_dict)
            chance = 3
            atom = random.choice(list(period_dict))
            atom_number = period_dict[atom].atomnumber
            name = get_string_input("Which atom has atomnumber " + str(atom_number) + " ?")
            while name != atom:
                chance -= 1
                if chance == 0:
                    print("Sorry the answer is " + str(atom) + ".")
                    break
                else:
                    print("Not right, " + str(chance) + " chances left." + "\n")
                    name = get_string_input("Which atom has atomnumber " + str(atom_number) + " ?")
            else:
                print("Correct!")

        elif choice == 4:           # 4 - Practice your knowledge of atomweights, answer is period_dict[atom].weight
            chance = 3
            atom = random.choice(list(period_dict))
            atom_weight = get_float_input("How much weight do u think atom " + atom + " has: " +
                                          str(period_dict[atom].weight * 2) + ", " + str(period_dict[atom].weight) +
                                          " or " + str(period_dict[atom].weight * 4) + " ?")
            while atom_weight != period_dict[atom].weight:
                chance -= 1
                if chance == 0:
                    print("Sorry the answer is " + str(period_dict[atom].weight) + ".")
                    break
                else:
                    print("Not right, " + str(chance) + " chances left." + "\n")
                    atom_weight = get_float_input("How much weight do u think atom " + atom + " has: " + str(
                        period_dict[atom].weight * 2) + ", " + str(period_dict[atom].weight) + " or " + str(
                        period_dict[atom].weight * 4) + " ?")
            else:
                print("Correct!")

        else:
            print("Alternative not available!")         # attempting with number outside of 1-5 will be reminded
        menu()
        choice = menu_choice()
    print("Tnx for visiting!")          # 5 - Exit


execute()
