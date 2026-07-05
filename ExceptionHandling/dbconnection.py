def connnectdb():
    print("connected to db")

def excutesql():
    print(8/0)
    print("executing sql query")

def closedb():
    print("db connection is closed")


connnectdb()
try:
 excutesql()
except ZeroDivisionError:
 print("execute sql error: ", "Zero divison error")

except Exception as e:
  print("execute sql error: ", type(e))
else:
 print("no error")
finally:
 closedb()