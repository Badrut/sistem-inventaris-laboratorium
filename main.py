from database import Database
from data_inventaris import DataInventaris
from menu import Menu
 
 
def main():
    db = Database()
    data_inventaris = DataInventaris(db)
    menu = Menu(data_inventaris)
    menu.jalankan()
 
 
if __name__ == "__main__":
    main()
