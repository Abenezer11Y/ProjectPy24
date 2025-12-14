ans = input("Say yes or no if you want to shut down.").upper()
def shut_down():
    if ans == "YES":
        print("Shutting Down")
    elif ans == "NO":
        print("Abort Shut Down")
    else:
        print("Sorry")
shut_down()