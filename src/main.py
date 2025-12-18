import sys
from distrib.input import inputDistribution
from distrib.testDistrib import testDistribution
from utils.menu import menu

def main():
    if "--test" in sys.argv:
        X, Y, P = testDistribution()
    else:
        X, Y, P = inputDistribution()
    menu(X, Y, P)

if __name__ == "__main__":
    main()
