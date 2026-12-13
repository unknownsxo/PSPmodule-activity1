import os
import mysql.connector

# CLASS 1 - DATABASE
class Database:
    """Connects to the MySQL database."""

    def __init__(self):
        """Creates the database connection."""
        self.db = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            database=os.getenv("DB_NAME")
        )


# CLASS 2 - CUSTOMER
class Customer:
    """Manages customer records in the database."""

    def __init__(self, database):
        """Uses the existing database connection."""
        self.db = database.db

    def show_Customer(self):
        """Returns all customer records."""
        cursor = self.db.cursor()
        cursor.execute("SELECT CustomerID, CustomerName")

        return cursor.fetchall()

    def add_Customer(self, name, city):
        """Adds a new customer to the database."""
        cursor = self.db.cursor()
        sql = "INSERT INTO Customer (CustomerName, City) VALUES (%s, %s)"
        cursor.execute(sql, (name, city))
        self.db.commit()


# CLASS 3 - DELIVERY
class Delivery:
    """Manages delivery records in the database."""

    def __init__(self, database):
        """Uses the existing database connection."""
        self.db = database.db

    def show_Deliveries(self):
        """Returns all delivery records."""
        cursor = self.db.cursor()
        cursor.execute("SELECT DeliveryID")

        return cursor.fetchall()
            
            
            
