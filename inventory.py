import sys
from decimal import Decimal
from cmath import inf, nan

class Product:
    """
    Represents a product stored in an inventory.

    Stores identifying, descriptive, pricing, and stock quantity information for a
    single inventory item. The product can be converted to a comma-separated string
    representation suitable for simple text-based storage.

    :ivar sku: Unique stock keeping unit stored in uppercase.
    :type sku: str
    :ivar name: Product name that must not be blank or contain commas.
    :type name: str
    :ivar price: Product price as a non-negative value.
    :type price: Decimal
    :ivar quantity: Available product quantity as a non-negative whole number.
    :type quantity: int
    """
    def __init__(self, sku, name, price, quantity): # add parameters for the property values
        self.sku = sku.upper() # string	- Stored in UPPERCASE. Must be unique across the inventory.
        self.name = name # string - Cannot be blank. Cannot contain commas, because commas separate values in the file.
        self.price = price # Decimal - Zero or more.
        self.quantity = quantity # int - A whole number, zero or more.

    def __str__(self):
        return f"{self.sku},{self.name},{self.price},{self.quantity}"


class InventoryManagement:
    """
    Manage inventory data stored in a comma-separated text file.

    Provides file-backed inventory management for products identified by SKU. The
    manager loads valid product records from the configured file, supports searching,
    adding, removing, updating, and reporting products, and persists changes back to
    the same file. Invalid records encountered during loading are reported and
    ignored.

    :ivar filename: Path to the inventory file used for loading and saving product
        data.
    :type filename: str
    """
    def __init__(self, filename, ouput_file=None):
        self.filename = filename
        if ouput_file is not None:
            self.output_file = ouput_file
        else:
            self.output_file = filename
        self.__products = []
        self.load_from_file()


    def load_from_file(self) -> None:
        try:
            with open(self.filename,"r",encoding="UTF-8") as file:
                # read each line in file and store it in a Product object
                products = []
                for line in file:
                    if self.verify_line(line):
                        sku,name,price,quantity = line.rstrip("\n").split(",")
                        if self.find_product(sku) is not None:
                            print(f"Error: duplicate sku ({sku}) in file, not adding line: {line}")
                            continue
                        products.append(Product(sku,name,Decimal(price),int(quantity)))
                self.__products = products
        except FileNotFoundError:
            # if the file does not exist, return without doing anything
            return

    def verify_line(self,line) -> bool:
        line = line.rstrip("\n")
        split_line = line.split(",")
        if len(split_line) != 4:
            print(f"Error: invalid line in file ({line})")
            return False
        sku,name,price,quantity = line.rstrip("\n").split(",")
        if sku.strip() == "":
            print(f"Error: invalid sku in line in file ({line})")
            return False
        if name.strip() == "":
            print(f"Error: invalid name in line in file ({line})")
            return False
        try:
            if float(price) < 0:
                print(f"Error: invalid price in line in file ({line})")
                return False
            if int(quantity) < 0:
                print(f"Error: invalid quantity in line in file ({line})")
                return False
        except (TypeError,ValueError):
            print(f"Error: invalid line in file ({line})")
            return False
        return True

    def save_to_file(self) -> None:
        try:
            with open(self.output_file, "w", encoding="UTF-8") as file:
                for prod in self.__products:
                    print(prod,file=file)
        except (FileNotFoundError, PermissionError):
            print("Error:","error writing file")
        print("Inventory successfully saved to file")


    def find_product(self, sku) -> Product | None:
        for prod in self.__products:
            if prod.sku == sku.upper():
                return prod
        return None


    def add_product(self) -> None:
        sku,error = self.__input_sku()
        if sku is None:
            print("Error:",error)
            return
        if self.find_product(sku) is not None:
            print("Error:",f"SKU {sku} already in inventory")
            return
        while(True):
            name,error = self.__input_name()
            if name is None:
                print("Error:",error)
            else:
                break
        while(True):
            price,error = self.__input_price()
            if price is None:
                print("Error:",error)
            else:
                break
        while(True):
            quantity,error = self.__input_quantity()
            if quantity is None:
                print("Error:",error)
            else:
                break

        # if we got to here, all vars in Product are valid so add to list and save file
        self.__products.append(Product(sku,name,price,quantity))
        self.save_to_file()


    def remove_product(self) -> None:
        sku = input("SKU to remove: ").upper()
        product = self.find_product(sku)
        if product is None:
            print("Error:","SKU not found")
            return
        self.__products.remove(product)
        self.save_to_file()


    def get_product(self) -> None:
        sku,error = self.__input_sku()
        if sku is None:
            print("Error:",error)
            return
        product = self.find_product(sku)
        if product is None:
            print("Error:","SKU not found")
            return
        print(product)


    def get_products_keyword(self) -> None:
        keyword = input("Keyword: ")
        if keyword.strip() == "":
            print("Error:","Keyword not found")
            return None
        for prod in self.__products:
            if keyword.lower() in prod.name.lower():
                print(prod)
        return

    def get_all_products(self,name_sorted=False) -> None:
        if len(self.__products) == 0:
            print("Inventory is empty")
            return
        result_list = self.__products
        result_list = sorted(result_list,key=lambda p: p.name.lower()
        if name_sorted
        else self.__products)
        for prod in result_list:
            print(prod)


    def update_product(self) -> None:
        sku,error = self.__input_sku()
        if sku is None:
            print("Error:",error)
            return
        product = self.find_product(sku)
        if product is None:
            print("Error:","SKU not found")
            return
        name,error = self.__input_name()
        if name is not None:
            product.name = name
        else:
            print("Error:",error,"  Value not changed")
        price,error = self.__input_price()
        if price is not None:
            product.price = price
        else:
            print("Error:",error,"  Value not changed")
        quantity,error = self.__input_quantity()
        if quantity is not None:
            product.quantity = quantity
        else:
            print("Error:",error,"  Value not changed")
        self.save_to_file()


    def get_inventory_report(self) -> None:
        quantity,error = self.__input_quantity()
        if quantity is None:
            print("Error:",error)
            return
        for prod in self.__products:
            if prod.quantity <= quantity:
                print(prod)


    def __input_sku(self) -> tuple:
        sku = input("SKU: ").upper()
        if sku.strip() == "":
            return None,"SKU can't be blank"
        elif "," in sku:
            return None,"SKU can't contain commas"
        return sku,""


    def __input_name(self) -> tuple:
        name = input("Name: ")
        if name.strip() == "":
            return None,"Name can't be blank"
        if "," in name:
            return None,"Name can't contain commas"
        return name,""


    def __input_price(self) -> tuple:
        try:
            price = input("Price: ")
            if price.strip() == "":
                return None,"Price can't be blank"
            price = Decimal(price)
            if price < 0:
                return None,"Price must be 0 or greater"
            elif price == inf or price == nan:
                return None,"Price must be a valid number"
        except (TypeError, ValueError):
            return None,"Invalid price"
        return price,""


    def __input_quantity(self) -> tuple:
        try:
            quantity = input("Quantity: ")
            if quantity.strip() == "":
                return None,"Quantity can't be blank"
            quantity = int(quantity)
            if quantity < 0:
                return None,"Quantity must be 0 or greater"
            if quantity == inf or quantity == nan:
                return None,"Quantity must be a valid number"
        except (TypeError, ValueError):
            return None,"Invalid quantity"
        return quantity,""

def print_options():
    print("\n1. Add product")
    print("2. Remove product")
    print("3. Get product by SKU")
    print("4. Get products by keyword")
    print("5. List all products")
    print("6. List all products sorted by name")
    print("7. Update product")
    print("8. Low stock report")
    print("9. Quit")

if __name__ == "__main__":
    filename = "inventory.txt"
    output_file = filename
    if len(sys.argv) == 2:
        filename = sys.argv[1]
        output_file = filename
    elif len(sys.argv) == 3:
        filename = sys.argv[1]
        output_file = sys.argv[2]
    elif len(sys.argv) > 3:
        print("Invalid number of arguments")
        sys.exit(1)

    inventory = InventoryManagement(filename,output_file)
    print_options()
    while True:
        choice = input("\nChoose an option (1-9): ").strip()
        if choice == "1":
            inventory.add_product()
        elif choice == "2":
            inventory.remove_product()
        elif choice == "3":
            inventory.get_product()
        elif choice == "4":
            inventory.get_products_keyword()
        elif choice == "5":
            inventory.get_all_products()
        elif choice == "6":
            inventory.get_all_products(True)
        elif choice == "7":
            inventory.update_product()
        elif choice == "8":
            inventory.get_inventory_report()
        elif choice == "9":
            inventory.save_to_file()
            break
        else:
            print("Error:","Invalid option")
            print_options()

