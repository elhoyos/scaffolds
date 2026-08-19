import argparse
from myapp.core import do_thing

def main():
    parser = argparse.ArgumentParser(prog="myapp")
    parser.add_argument("name")
    args = parser.parse_args()
    print(do_thing(args.name))

if __name__ == "__main__":
    main()