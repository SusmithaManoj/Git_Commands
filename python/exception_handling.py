# a=10
# b=0
# print(a/b)
try:
    # from math import ss
    # s={"a":10,"b":2}
    a=[10,2,3,4,5]
    # a=int(input("Enter a number:"))
    # b=int(input("Enter a number:"))
    # print(a+b)
    # print(s["c"])
    print(a[5])
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("please enter the number only")
except TypeError:
    print("Value type is incorrect")
except IndexError:
    print("incorrect index posistion")
except KeyError:
    print("undefined key")
except NameError:
    print("invalid")
except FileNotFoundError:
    print("file not found")
except AttributeError:
    print("incorrect attribute")
except ImportError:
    print("Import is incorrect")