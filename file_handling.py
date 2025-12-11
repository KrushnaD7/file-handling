from pathlib import Path
import os

def show():
  global p,path
  
  path = Path('')
  items = list(path.rglob('*'))
  for i, items in enumerate(items):
    print(f' {i+1} : {items} ')
  
   
  # name = int(input("Enter Your File NO. :"))
  # for i in range(len(items)):
  #   if (name == i ):
  #     p = Path(name)
  


    

def creting():
  try:
    show()
    name = input("Enter file Name :")
    p = Path(name)    
    
    if not p.exists():
      with open(p,"w") as f:
        data = input("Enter Your Data : ")
        f.write(data)
      print("File ban gai ")
    else:
      print("this file already exist")  
  except Exception as err:
    print(f"Error occures is {err}")
  

def reading():
  try:  
    show()
    name = input("Which file you want to see :")
    p = Path(name)
    if p.exists() and p.is_file():
      with open(p,"r") as f:
        data = f.read()
        print(data)
      print("Done")
    else:
      print("not exist")
  except Exception as err:
    print(f"Error occures is {err}")

def updating():
  try:
    show()
    name = input("Which file you want To update :")
    p = Path(name)
    if p.exists() and p.is_file():
      print("Enetr 1 for Rename File ")
      print("Enetr 2 for overwrithing File")
      print("Enetr 3 for Append File")      
    else:
      print("File does't not exist ")  
    

    res = int(input("Enter Your resonse :"))
    if res == 1:
      name2 = input("Enter New Name :")
      p2 = Path(name2)
      p.rename(p2)
      print(f"{p} is Rename to {name2}")
    if res == 2:
      with open(p,"w") as f:
        print("All data deleted")
        data = input("Enter new Data :")
        f.write(data) 
        print("New Data add successfully") 
    if res == 3:
      with open(p,"a") as f:
        data = input("Enter  Data  to de add :")
        f.write(data)
        print(f"New data add on successfully")

  except Exception as err:
    print(f"Error occures is {err}")

   
def deletion():
  try:
    show()
    name = input("Which FIle want to delete :")
    p = Path(name)
    if p.exists() and p.is_file():
      os.remove(p)
      print("Delete successfully")
    else:
      print("file not Exist")  
  except Exception as err:
    print(f"Error occures is {err}")


try:
  while True:
    print("Press 1 for creating File")
    print("Press 2 for reading File")
    print("Press 3 for updataing File")
    print("Press 4 for deleteting File")
    print("Enter 5 for Exist from loop")
    ch = int(input("Enter what do you want :"))
    if ch == 1 :
      creting()
    elif ch == 2:
      reading()
    elif ch == 3:

      updating()
    elif ch== 4:
      deletion()
    elif ch == 5:
      break  
except Exception as err:
  print(f"lag gaye {err}")







