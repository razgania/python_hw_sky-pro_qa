def funcA():
	print("Начали выполнять А")
	funcB()
	print("Закончили выполнять А")

def funcB():
	print("Начали выполнять B")
	print(local)
	print("Закончили выполнять B")