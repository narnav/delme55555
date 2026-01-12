from enum import Enum
import json
from pathlib import Path
import sqlite3
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# Create engine (SQLite database file)
engine = create_engine('sqlite:///my_database.db', echo=True)

# Base class for models
Base = declarative_base()


class Contact(Base):
    __tablename__ = 'contacts'

    id = Column(Integer, primary_key=True)
    user_name = Column(String, nullable=False)
    email = Column(String, nullable=False)

    def __repr__(self):
        return f"<Contact(id={self.id}, user_name='{self.user_name}', age={self.email})>"


# Create a session factory
Session = sessionmaker(bind=engine)
session = Session()

# c= Contact(user_name="wagaaaaa",email="aaaaaaaaaaa")
# print(c)

# exit()
file_path = Path("contacts.json")

contacts=[{"user_name":"waga","email":"wa@ga.com"},{"user_name":"baga","email":"ba@ga.com"}]

class Actions(Enum):
    ADD = 1
    DISPALY = 2
    DELETE = 3
    EXIT = 4
    REMOVE =5

def menu():
    for action in Actions:
        print(f"{action.value} - {action.name}")
    return Actions( int( input("Your selection?")))

def print_contacts(contacts):
    for contact in contacts:
        print(f"user_name: {contact["user_name"]}, Email:{contact["email"]}")

if __name__ == "__main__":

    Base.metadata.create_all(engine)
    # if file_path.exists() and file_path.is_file():
    #     with open("contacts.json", "r", encoding="utf-8") as f:
    #         contacts = json.load(f)
    # else:
    #     print("not exist")

    # while True:
    #     user_selection = menu()
    #     if user_selection == Actions.EXIT : 
    #         # r - read , a - append
    #         with open("contacts.json", "w", encoding="utf-8") as f:
    #             json.dump(contacts, f, indent=2)
    #         exit()
    #     if user_selection == Actions.DISPALY : 
    #         print_contacts(contacts)
    #     if user_selection == Actions.ADD : 
    #         contacts.append({"user_name":input("user_name?"),"email":input("email?")})
    
