def tokenize(source):
    return source.replace("(", " ( ").replace(")", " ) ").split()


if __name__ == "__main__":
    print(tokenize("(+ 1 2)"))
