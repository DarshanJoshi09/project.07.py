def create_file(fname):
    f = open(fname, "w")
    f.close()
    print("File created successfully!")

def write_file(fname, data):
    f = open(fname, "w")
    f.write(data)
    f.close()
    print("Data written successfully!")

def read_file(fname):
    f = open(fname, "r")
    print("File Content:")
    print(f.read())
    f.close()

def append_file(fname, data):
    f = open(fname, "a")
    f.write("\n" + data)
    f.close()
    print("Data appended successfully!")
