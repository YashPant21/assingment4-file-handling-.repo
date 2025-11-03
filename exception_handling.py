import io
try:
    with open("file10.txt", "wt") as fh:
        fh.write("Hello")
        fh.close()
except FileNotFoundError as file_err:
    print("File that you are trying to open does not exist")
    print(file_err)
except io.UnsupportedOperation as io_err:
    print(io_err)


finally:
    print("Finally Block")
# else block will only succeed when there is no error :
fh.close()
