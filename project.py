from pyfiglet import Figlet
from time import sleep
import sys

f = Figlet(font='slant')
print(f.renderText('Expense Tracker'))

def showMenu():
	print("\n" + "What would you like to do?" + "\n")
	print("Options:")
	print("[1] View Expenses")
	print("[2] View Friends")
	print("[3] View Groups")
	print("[4] View Current Balance")
	print("[0] Exit")

	choice = int(input("Choice: "))
	return choice

def ExpenseMenu():
	print("What would you like to do?" + "\n")
	print("Options:")
	print("[1] View Expenses")
	print("[2] Add an Expense")
	print("[3] Delete an Expense")
	print("[4] Search for Expense")
	print("[5] Update an Expense")
	print("[0] Return to Main Menu")

	choice = int(input("Choice: "))
	return choice

def FriendsMenu():
	print("What would you like to do?" + "\n")
	print("Options:")
	print("[1] View Friends")
	print("[2] Add a Friend")
	print("[3] Delete a Friend")
	print("[4] Search for Friend")
	print("[5] Update a Friend")
	print("[0] Return to Main Menu")

	choice = int(input("Choice: "))
	return choice

def GroupMenu():
	print("What would you like to do?" + "\n")
	print("Options:")
	print("[1] View Groups")
	print("[2] Add a Group")
	print("[3] Delete a Group")
	print("[4] Search for Group")
	print("[5] Update a Group")
	print("[0] Return to Main Menu")

	choice = int(input("Choice: "))
	return choice

def ViewExpenses():
	print("What would you like to view?" + "\n")
	print("Options:")
	print("[1] View all Expenses")
	print("[2] View monthly Expense")
	print("[3] View Expenses with a Friend")
	print("[4] View Expenses with a Group")
	print("[0] Return to Expenses Menu")

	choice = int(input("Choice: "))
	return choice

def ViewFriends():
	print("What would you like to view?" + "\n")
	print("Options:")
	print("[1] View all Friends")
	print("[2] View Friends with Balance")
	print("[0] Return to Friends Menu")

	choice = int(input("Choice: "))
	return choice

def ViewGroups():
	print("What would you like to view?" + "\n")
	print("Options:")
	print("[1] View all Groups")
	print("[2] View Groups with Balance")
	print("[0] Return to Groups Menu")

	choice = int(input("Choice: "))
	return choice

def FriendExpense():
	print("Friends: " + "\n")
	print("Choose a Friend")
	choice = input("Choice: ")
	print("Expenses: ")

def GroupExpense():
	print("Groups: " + "\n")
	print("Choose a Group")
	choice = input("Choice: ")
	print("Expenses: ")

while True:
	c = showMenu()

	if c == 1:
		expense = True;
		while expense:
			c = ExpenseMenu()

			if c == 1 :
				viewexpenses = True;
				while viewexpenses:
					c = ViewExpenses()

					if c == 1:
						print("View all Expenses")

					elif c == 2:
						print("View monthly Expense")

					elif c == 3:
						FriendExpense()

					elif c == 4:
						GroupExpense()

					elif c == 0:
						viewexpenses = False;

					else:
						print("Invalid input")

			elif c == 2:
				print("Add an Expense" + "\n")

			elif c == 3:
				print("Delete an Expense" + "\n")

			elif c == 4:
				print("Search for Expense" + "\n")

			elif c == 5:
				print("Update an Expense" + "\n")

			elif c == 0:
				expense = False

			else:
				print("Invalid input")
        
	elif c == 2:
		friend = True;
		while friend:
			c = FriendsMenu()

			if c == 1 :
				viewfriends = True;
				while viewfriends:
					c = ViewFriends()

					if c == 1:
						print("View all Friends")

					elif c == 2:
						print("View Friends with Balance")

					elif c == 0:
						viewfriends = False;

					else:
						print("Invalid input")

			elif c == 2:
				print("Add a Friend" + "\n")

			elif c == 3:
				print("Delete a Friend" + "\n")

			elif c == 4:
				print("Search for Friend" + "\n")

			elif c == 5:
				print("Update a Friend" + "\n")

			elif c == 0:
				friend = False

			else:
				print("Invalid input")

	elif c == 3:
		group = True;
		while group:
			c = GroupMenu()

			if c == 1 :
				viewgroups = True;
				while viewgroups:
					c = ViewGroups()

					if c == 1:
						print("View all Groups")

					elif c == 2:
						print("View Groups with Balance")

					elif c == 0:
						viewgroups = False;

					else:
						print("Invalid input")

			elif c == 2:
				print("Add a Group" + "\n")

			elif c == 3:
				print("Delete a Group" + "\n")

			elif c == 4:
				print("Search for Group" + "\n")

			elif c == 5:
				print("Update a Group" + "\n")

			elif c == 0:
				group = False

			else:
				print("Invalid input")

	elif c == 4:
		print("Current Balance: ")

	elif c == 0:
		print("Program exits...Bye")
		exit()

	else:
		print("Invalid input")

