from pyfiglet import Figlet
from api import MariaDBAPI


def runApp():
    global api
    api = MariaDBAPI()
    showSignInSignUp()


def showSignInSignUp():
    while 1:
        print("\n==================")
        print("[1] Sign In")
        print("[2] Sign Up")
        print("[0] Exit")
        choice = input("Choice: ")
        if choice == "1":
            choice = showSignIn()
        elif choice == "2":
            showSignUp()
        elif choice == "0":
            break
        else:
            print("Wrong input!")
        if choice == "0":
            break


def showSignIn():
    global myusername
    print("\n=======SIGN-IN=======")
    myemail = input("Email: ")
    myusername = input("Username: ")
    res = api.signIn(myusername, myemail)
    choice = None
    if (res):
        print("Signed In!")
        choice = showMainMenu()
    else:
        print("Wrong Username!")
    if choice == "0":
        return "0"


def showSignUp():
    print("\n=======SIGN-UP=======")
    email = input("Email: ")
    username = input("Username: ")
    #res = api.signUpEmail(email)
    res = api.signUp(username, email)
    if (res):
        print("Signed Up!")
    else:
        print("Username already taken!")


def showMainMenu():
    while 1:
        print("\n=======MAIN-MENU=======")
        print("[1] Expenses")
        print("[2] Friends")
        print("[3] Groups")
        print("[9] Sign Out")
        print("[0] Exit")
        choice = input("Choice: ")
        if choice == "1":
            showExpensesMenu()
        elif choice == "2":
            showFriendMenu()
        elif choice == "3":
            showGroupMenu()
        elif choice == "9":
            break
        elif choice == "0":
            return "0"
        else:
            print("Wrong Input!")


def showExpensesMenu():
    while 1:
        print("\n=======EXPENSE-SUMMARY=======")
        lent_money = api.cumulativeOwe()
        debt = api.cumulativeDebt()
        print(f"\nCumulatively, you are owed P{lent_money}!")
        print(f"You also have an overall debt of P{debt}.\n")
        print("[1] Owed Money with Groups ")
        print("[2] Owed Money by Friends")
        print("[3] Expenses within a month")
        print("[0] Back")
        choice = input("Choice: ")
        if choice == "1":
            showGroupDebts()
        elif choice == "2":
            showFriendDebts()
        elif choice == "3":
            showExpenseWithinMonth()
        elif choice == "0":
            break
        else:
            print("Wrong Input!")


def showGroupDebts():
    while 1:
        res = api.getGroupDebts()
        if res == -1:
            print("No groups found!")
            input("\nPress ENTER to continue")
            break

        print("\n=======MY-GROUPS=======")
        for row in res:
            print("["+str(row[0]).zfill(4)+"] " +
                  row[1] + " [P"+str(row[2]) + "] ")
        input("\nPress ENTER to continue")
        break


def showFriendDebts():
    while 1:
        res = api.getFriendDebts()
        if res == -1:
            print("No friends found!")
            input("\nPress ENTER to continue")
            break

        print("\n=======MY-FRIENDS=======")
        for row in res:
            print("["+str(row[0]).zfill(4)+"] " +
                  row[1] + " [P"+str(row[2]) + "] ")
        input("\nPress ENTER to continue")
        break


def showExpenseWithinMonth():
    while 1:
        res = api.getExpenseWithinMonth()
        if len(res) == 0:
            print("No expenses found!")
            input("\nPress ENTER to continue")
            break

        print("\n=======EXPENSES-WITHIN-A-MONTH=======")
        for row in res:
            print(
                f"Paid P{row[1]} under Group {row[2]} paying the expense {row[0]} on {row[3]}")
        input("\nPress ENTER to continue")
        break


def showGroupMenu():
    while 1:
        print("\n=======GROUPS=======")
        print("[1] My Groups")
        print("[2] Create a Group")
        print("[3] Delete a Group")
        print("[0] Back")
        choice = input("Choice: ")
        if choice == "1":
            showMyGroupsMenu()
        elif choice == "2":
            showCreateGroup()
        elif choice == "3":
            showDeleteGroup()
        elif choice == "0":
            break
        else:
            print("Wrong Input!")

def showMyGroupsMenu():
    while 1:
            print("\n=======GROUPS=======")
            print("[1] All My Groups")
            print("[2] Search for a Group")
            print("[0] Back")
            choice = input("Choice: ")
            if choice == "1":
                showMyGroups()
            elif choice == "2":
                res = api.getMyGroups()
                if len(res) == 0:
                    print("No groups found!")
                    input("\nPress ENTER to continue")
                    break
                choice1 = input("\nEnter Group Name: ")
                showSearchedGroup(choice1)
            elif choice == "0":
                break
            else:
                print("Wrong Input!")

def showMyGroups():
    while 1:
        res = api.getMyGroups()
        if len(res) == 0:
            print("No groups found!")
            input("\nPress ENTER to continue")
            break

        print("\n=======MY-GROUPS=======")
        groupids = []
        for row in res:
            print("["+str(row[0]).zfill(4)+"] "+row[1])
            groupids.append(str(row[0]).zfill(4))
        print("\n[0] Back ")
        choice = input("\nChoice: ")
        if (choice in groupids):
            showGroup(choice)
        elif choice == "0":
            break
        else:
            print("Wrong Input!")

def showSearchedGroup(groupname):
    while 1:
        res = api.getMyGroups()
        if len(res) == 0:
            print("No groups found!")
            input("\nPress ENTER to continue")
            break
        groupids = []
        for row in res:
            groupids.append(str(row[0]).zfill(4))

        res = api.getGroupNamebySearch(groupname)
        print("\n=======GROUP=======")
        print("[" + str(res[0][1]).zfill(4)+"] " + str(res[0][1]))

        groupid = input("\nEnter Group ID to confirm: ")
        res = api.getDebtsInGroup(groupid)
        print("Members:")
        for member in res:
            if member[2].lower() == myusername.lower():
                print("  "+member[2]+" (You)")
            elif member[1] < 0:
                print("  "+member[2]+" (You owe "+str(member[1]*-1)+")")
            elif member[1] > 0:
                print("  "+member[2]+" (Owes you "+str(member[1])+")")
            else:
                print("  "+member[2])

        print("\n[1] Add a member")
        print("[2] Add an expense")
        print("[3] Pay a member")
        print("[4] Expenses")
        print("[0] Back")
        choice = input("\nChoice: ")
        if choice == "1":
            showAddMember(groupid)
        elif choice == "2":
            showAddExpense(groupid)
        elif choice == "3":
            showPayMember(groupid)
        elif choice == "4":
            showGroupExpenses(groupid)
        elif choice == "0":
            break
        else:
            print("Wrong Input")

def showGroup(groupid):
    while 1:
        res = api.getGroupName(groupid)
        print("\n======="+res[0][0]+"=======")
        res = api.getDebtsInGroup(groupid)
        print("Members:")
        for member in res:
            if member[2].lower() == myusername.lower():
                print("  "+member[2]+" (You)")
            elif member[1] < 0:
                print("  "+member[2]+" (You owe "+str(member[1]*-1)+")")
            elif member[1] > 0:
                print("  "+member[2]+" (Owes you "+str(member[1])+")")
            else:
                print("  "+member[2])

        print("\n[1] Add a member")
        print("[2] Add an expense")
        print("[3] Pay a member")
        print("[4] Expenses")
        print("[0] Back")
        choice = input("\nChoice: ")
        if choice == "1":
            showAddMember(groupid)
        elif choice == "2":
            showAddExpense(groupid)
        elif choice == "3":
            showPayMember(groupid)
        elif choice == "4":
            showGroupExpenses(groupid)
        elif choice == "0":
            break
        else:
            print("Wrong Input")


def showGroupExpenses(groupid):
    res = api.getGroupExpenses(groupid)
    print("\n=======EXPENSES=======")
    total = 0
    if len(res) == 0:
        print("There are no expenses in this group!")
    else:
        for expense in res:
            print("P"+str(expense[1])+"\t"+expense[0]+" ("+expense[2]+")")
            total += expense[1]
        print("\nTotal: P"+str(total))
    input("\nPress ENTER to continue.")


def showPayMember(groupid):
    print("\n=======PAY=======")
    res = api.getDebtsInGroup(groupid)
    hasdebt = False

    print("Members you owe to:")
    for member in res:
        if member[1] < 0 and member[2].lower() != myusername.lower():
            print("  "+member[2]+" (You owe "+str(member[1]*-1)+")")
            hasdebt = True
    if hasdebt:
        username = input("\nUsername: ")
        amount = input("Amount: ")
        res = api.payMemberInGroup(amount, groupid, username)
        print(res)

    else:
        print("You do not owe to any member to this group!")
        input("\nPress ENTER to continue.")


def showAddExpense(groupid):
    print("\n=======ADD-AN-EXPENSE=======")
    expensename = input("Expense Name: ")
    amount = int(input("Amount: "))
    date = input("Date (Month DD, YYYY): ")
    api.createExpense(expensename, amount, groupid, date)


def showAddMember(groupid):
    res = api.friendsNotInGroup(groupid)
    print("\n=======ADD-A-MEMBER=======")
    print("Friends:")
    if len(res) == 0:
        print("All of your friends are in this group!")
        input("\nPress ENTER to continue.")
    else:
        for friend in res:
            print("  "+friend[0])
        username = input("\nUsername: ")
        status = api.addFriendToGroup(username, groupid)
        if status:
            print(f"Successfully added {username}!")
        else:
            print("Friend not found!")


def showCreateGroup():
    print("\n=======CREATE-A-GROUP=======")
    groupname = input("Group Name: ")
    res = api.createGroup(groupname)
    if res:
        print("Successfully created "+groupname+" group!")
    else:
        print("Error creating "+groupname+" group!")


def showDeleteGroup():
    while 1:
        res = api.getMyGroups()
        if len(res) == 0:
            print("There are no groups to delete!")
            input("\nPress ENTER to continue")
            break

        print("\n=======DELETE-GROUP=======")
        groupids = []
        for row in res:
            print("["+str(row[0]).zfill(4)+"] "+row[1])
            groupids.append(str(row[0]).zfill(4))
        print("\n[0] Back ")
        choice = input("\nChoice: ")
        if (choice in groupids):
            status = api.deleteGroup(choice)
            if status:
                print(f"Deleted group with id: {choice}")
            else:
                print("Group not found!")
        elif choice == "0":
            break
        else:
            print("Wrong Input!")


def showFriendMenu():
    while 1:
        print("\n=======FRIENDS=======")
        print("[1] My Friends")
        print("[2] Show Friend Requests")
        print("[3] Add friend")
        print("[4] Delete friend")
        print("[0] Back")
        choice = input("Choice: ")
        if choice == "1":
            showMyFriendsMenu()
            break
        elif choice == "2":
            showFriendRequests()
            break
        elif choice == "3":
            username = input("Enter username: ")
            showAddFriend(username)
            break
        elif choice == "4":
            showDeleteFriend()
            break
        elif choice == "0":
            break
        else:
            print("Wrong Input!")

def showMyFriendsMenu():
    while 1:
        print("\n=======FRIENDS=======")
        print("[1] All My Friends")
        print("[2] Search for Friends")
        print("[0] Back")
        choice = input("Choice: ")
        if choice == "1":
            showMyFriends()
        elif choice == "2":
            res = api.getFriends()
            if len(res) == 0:
                print("You have no friends!")
                input("\nPress ENTER to continue")
                break
            username = input("Enter friend's username: ")
            showMySearchedFriends(username)
        elif choice == "0":
            break
        else:
            print("Wrong Input!")

def showMySearchedFriends(username):
    res = api.getFriendbySearch(username)
    print("\n=======FRIEND=======")
    print("[" + str(res[0][1]).zfill(4)+"] " + str(res[0][1]) + " " + str(res[0][2]))

def showMyFriends():
    while 1:
        res = api.getFriends()
        if len(res) == 0:
            print("You have no friends!")
            input("\nPress ENTER to continue")
            break

        print("\n=======MY-FRIENDS=======")
        friendids = []
        for row in res:
            print("["+str(row[0]).zfill(4)+"] "+row[1])
            friendids.append(str(row[0]).zfill(4))
        print("\n[0] Back ")
        choice = input("\nChoice: ")
        if (choice in friendids):
            showFriend(choice)
        elif choice == "0":
            break
        else:
            print("Wrong Input!")


def showFriend(friendid):
    res = api.getFriend(friendid)
    if len(res) == 0:
        print("Match not found!")
        input("Press ENTER to continue")

    print("\n=======EXPENSE-WITH-FRIEND=======")
    for row in res:
        print(f"> Agreed to split bills for {row[0]} on {row[1]}")


def showFriendRequests():
    while 1:
        res = api.getFriendRequests()
        if len(res) == 0:
            print("You have no pending friend requests")
            input("\nPress ENTER to continue")
            break
        print("\n=======FRIEND-REQUESTS=======")
        frusernames = []
        for row in res:
            print("["+str(row[0]).zfill(4)+"] "+row[1])
            frusernames.append(row[1])
        print("\n[0] Back ")
        choice = input("\nAdd by username: ")
        if (choice in frusernames):
            showAddFriend(choice)
        elif choice == "0":
            break
        else:
            print("User not found!")


def showAddFriend(username):
    email = input("Enter friend's email: ")
    res = api.addFriend(username, email)
    if res:
        print(f"Successfully added {username}")
    else:
        print("Username not found!")


def showDeleteFriend():
    while 1:
        res = api.getFriends()
        if len(res) == 0:
            print("You have no friends!")
            input("\nPress ENTER to continue.")
            break

        print("\n=======MY-FRIENDS=======")
        frusernames = []
        for row in res:
            print("["+str(row[0]).zfill(4)+"] "+row[1])
            frusernames.append(row[1])
        print("\n[0] Back ")
        choice = input("Delete by username: ")
        if choice in frusernames:
            status = api.deleteFriend(choice)
            if status:
                print(f"Removed {choice} as friend.")
            else:
                print("Friend not found!")
        elif choice == "0":
            break
        else:
            print("Friend not found!")


f = Figlet(font="slant")
print(f.renderText("Expense Tracker"))

runApp()


# def mainMenu():
#     print("\n[1] Sign In")
#     print("[2] Sign Up")
#     print("[3] Exit")
#     choice = int(input("Choice: "))
#     return choice


# def signIn():
#     print("\nSign In")
#     username = input("Username: ")
#     cur.execute("SELECT * FROM user WHERE username=?;", (username,))
#     rows = cur.fetchall()
#     if len(rows) == 1:
#         return rows[0][0]
#     else:
#         print("No username found!")
#         return False


# def signUp():
#     print("\nSign Up")
#     username = input("Username: ")
#     cur.execute("SELECT * FROM user WHERE username=?;", (username,))
#     rows = cur.fetchall()
#     if len(rows) == 0:
#         cur.execute("INSERT INTO user (username) VALUES (?)", (username,))
#         conn.commit()
#     else:
#         print("Username already exists!")


# def showMenu():
#     print("\n" + "What would you like to do?" + "\n")
#     print("Options:")
#     print("[1] View Expenses")
#     print("[2] View Friends")
#     print("[3] View Groups")
#     print("[4] View Current Balance")
#     print("[0] Exit")

#     choice = int(input("Choice: "))
#     return choice


# def ExpenseMenu():
#     print("What would you like to do?" + "\n")
#     print("Options:")
#     print("[1] View Expenses")
#     print("[2] Add an Expense")
#     print("[3] Delete an Expense")
#     print("[4] Search for Expense")
#     print("[5] Update an Expense")
#     print("[0] Return to Main Menu")

#     choice = int(input("Choice: "))
#     return choice


# def FriendsMenu():
#     print("What would you like to do?" + "\n")
#     print("Options:")
#     print("[1] View Friends")
#     print("[2] Add a Friend")
#     print("[3] Delete a Friend")
#     print("[4] Search for Friend")
#     print("[5] Update a Friend")
#     print("[6] View Friend Requests")
#     print("[0] Return to Main Menu")

#     choice = int(input("Choice: "))
#     return choice


# def GroupMenu():
#     print("What would you like to do?" + "\n")
#     print("Options:")
#     print("[1] View Groups")
#     print("[2] Add a Group")
#     print("[3] Delete a Group")
#     print("[4] Search for Group")
#     print("[5] Update a Group")
#     print("[0] Return to Main Menu")

#     choice = int(input("Choice: "))
#     return choice


# def ViewExpenses():
#     print("What would you like to view?" + "\n")
#     print("Options:")
#     print("[1] View all Expenses")
#     print("[2] View monthly Expense")
#     print("[3] View Expenses with a Friend")
#     print("[4] View Expenses with a Group")
#     print("[0] Return to Expenses Menu")

#     choice = int(input("Choice: "))
#     return choice


# def ViewFriends():
#     print("What would you like to view?" + "\n")
#     print("Options:")
#     print("[1] View all Friends")
#     print("[2] View Friends with Balance")
#     print("[0] Return to Friends Menu")

#     choice = int(input("Choice: "))
#     return choice


# def ViewGroups():
#     print("What would you like to view?" + "\n")
#     print("Options:")
#     print("[1] View all Groups")
#     print("[2] View Groups with Balance")
#     print("[0] Return to Groups Menu")

#     choice = int(input("Choice: "))
#     return choice


# def FriendExpense():
#     print("Friends: " + "\n")
#     print("Choose a Friend")
#     choice = input("Choice: ")
#     print("Expenses: ")


# def GroupExpense():
#     print("Groups: " + "\n")
#     print("Choose a Group")
#     choice = input("Choice: ")
#     print("Expenses: ")


# def showAddFriend(userid):
#     username = input("Enter a username: ")
#     cur.execute(
#         "SELECT * FROM user WHERE username=? AND userid!=?;", (username, userid)
#     )
#     rows = cur.fetchall()
#     if len(rows) == 1:
#         print(userid, rows[0][0])
#         cur.execute("INSERT INTO friend VALUES (?,?)", (userid, rows[0][0]))
#         conn.commit()
#         print("Sent a request to " + username + ".\n")
#     else:
#         print("Did not found!\n")


# def showFriendRequests(userid):
#     cur.execute("SELECT * FROM friend WHERE useridb=?", (userid))
#     rows = cur.fetchall()


# def logInAs(userid):
#     while True:
#         c = showMenu()

#         if c == 1:
#             expense = True
#             while expense:
#                 c = ExpenseMenu()
#                 if c == 1:
#                     viewexpenses = True
#                     while viewexpenses:
#                         c = ViewExpenses()

#                         if c == 1:
#                             print("View all Expenses")

#                         elif c == 2:
#                             print("View monthly Expense")

#                         elif c == 3:
#                             FriendExpense()

#                         elif c == 4:
#                             GroupExpense()

#                         elif c == 0:
#                             viewexpenses = False

#                         else:
#                             print("Invalid input")

#                 elif c == 2:
#                     print("Add an Expense" + "\n")

#                 elif c == 3:
#                     print("Delete an Expense" + "\n")

#                 elif c == 4:
#                     print("Search for Expense" + "\n")

#                 elif c == 5:
#                     print("Update an Expense" + "\n")

#                 elif c == 0:
#                     expense = False

#                 else:
#                     print("Invalid input")

#         elif c == 2:
#             friend = True
#             while friend:
#                 c = FriendsMenu()

#                 if c == 1:
#                     viewfriends = True
#                     while viewfriends:
#                         c = ViewFriends()

#                         if c == 1:
#                             print("View all Friends")

#                         elif c == 2:
#                             print("View Friends with Balance")

#                         elif c == 0:
#                             viewfriends = False

#                         else:
#                             print("Invalid input")

#                 elif c == 2:
#                     print("Add a Friend" + "\n")
#                     showAddFriend(userid)

#                 elif c == 3:
#                     print("Delete a Friend" + "\n")

#                 elif c == 4:
#                     print("Search for Friend" + "\n")

#                 elif c == 5:
#                     print("Update a Friend" + "\n")

#                 elif c == 6:
#                     showFriendRequests(userid)

#                 elif c == 0:
#                     friend = False

#                 else:
#                     print("Invalid input")

#         elif c == 3:
#             group = True
#             while group:
#                 c = GroupMenu()

#                 if c == 1:
#                     viewgroups = True
#                     while viewgroups:
#                         c = ViewGroups()

#                         if c == 1:
#                             print("View all Groups")

#                         elif c == 2:
#                             print("View Groups with Balance")

#                         elif c == 0:
#                             viewgroups = False

#                         else:
#                             print("Invalid input")

#                 elif c == 2:
#                     print("Add a Group" + "\n")

#                 elif c == 3:
#                     print("Delete a Group" + "\n")

#                 elif c == 4:
#                     print("Search for Group" + "\n")

#                 elif c == 5:
#                     print("Update a Group" + "\n")

#                 elif c == 0:
#                     group = False

#                 else:
#                     print("Invalid input")

#         elif c == 4:
#             print("Current Balance: ")

#         elif c == 0:
#             print("Program exits...Bye")
#             exit()

#         else:
#             print("Invalid input")


# while True:
#     c = mainMenu()
#     if c == 1:
#         userid = signIn()
#         if userid != False:
#             logInAs(userid)

#     elif c == 2:
#         c = signUp()
#     elif c == 3:
#         break


# print(api.signIn("jerico"))
# print(api.addFriendToGroup("jane",2))
# print(api.signIn("jane"))
# print(api.getFriendRequests())
# print(api.acceptFriendRequest("jerico"))
# print(api.getFriends())
# print(api.getMyGroups())
# print(api.createGroup("nagits"))
# print(api.signIn("jerico"))
# print(api.getFriends())
# print(api.getFriendRequests())
# print(api.createGroup("Era"))
# print(api.getMyGroups())
# print(api.signUp("jane"))
# print(api.signIn("jerico"))
# print(api.createGroup("KDA"))
# print(api.signUp("Era"))
# print(api.addFriend("jane"))


# print(api.signUp("jerico"))
# print(api.signUp("jane"))
# print(api.signIn("jerico"))
# print(api.addFriend("jane"))
# print(api.signIn("jane"))
# print(api.createGroup("nagits"))
# print(api.getMyGroups())
# print(api.getFriends())
# print(api.getFriendRequests())
# print(api.acceptFriendRequest("jane"))
# print(api.getFriendRequests())
# print(api.getFriends())
# print(api.signup("jane"))
# print(api.test())
# print(api.userid)
# print(api.userid)
# print(api.signup("jerico"))
# print(api.userid)
