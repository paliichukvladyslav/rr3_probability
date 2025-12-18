from distrib.input import inputDistribution
from utils.menu import menu

def main():
    X, Y, P = inputDistribution()
    menu(X, Y, P)

if __name__ == "__main__":
    main()
