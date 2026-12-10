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
    :type price: float
    :ivar quantity: Available product quantity as a non-negative whole number.
    :type quantity: int
    """
    def __init__(self, sku, name, price, quantity): # add parameters for the property values
        self.sku = sku.upper() # string	- Stored in UPPERCASE. Must be unique across the inventory.
        self.name = name # string - Cannot be blank. Cannot contain commas, because commas separate values in the file.
        self.price = price # float - Zero or more.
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
    def __init__(self, filename):
        self.filename = filename
        self.__products = []
        self.load_from_file()

 
    def load_from_file(self):
        try:
            with open(self.filename,"r",encoding="UTF-8") as file:
                # read each line in file and store it in a Product object
                self.__products = [Product(s,n,float(p),int(q)) for line in file for s,n,p,q in [(line.rstrip("\n")).split(",")] if self.verify_line(line) == True]
        except FileNotFoundError:
            # if the file does not exist, return without doing anything
            # print(f"file ({self.filename}) not found")
            return
        return

    def verify_line(self,line):
        line = line.rstrip("\n")
        split_line = line.split(",")
        if len(split_line) == 0 or len(split_line) > 4:
            print(f"Error: invalid line in file ({line})")
            return False
        sku,name,price,quantity = line.rstrip("\n").split(",")
        if sku == "":
            print(f"Error: invalid sku in line in file ({line})")
            return False
        if name == "":
            print(f"Error: invalid name in line in file ({line})")
            return False
        try:
            if float(price) < 0:
                print(f"Error: invalid price in line in file ({line})")
                return False
            if int(quantity) < 0:
                print(f"Error: invalid quantity in line in file ({line})")
                return False
        except TypeError,ValueError:
            print(f"Error: invalid line in file ({line})")
            return False
        return True
 
    def save_to_file(self):
        try:
            with open(self.filename, "w", encoding="UTF-8") as file:
                for prod in self.__products:
                    print(prod,file=file)
        except FileNotFoundError, PermissionError:
            print("Error:","error writing file")


    def find_product(self, sku) -> Product | None:
        for prod in self.__products:
            # print(prod.sku)
            if prod.sku == sku.upper():
                return prod
        return None


    def add_product(self):
        sku,error = self.__input_sku()
        if sku == None:
            print("Error:",error)
            return
        if self.find_product(sku) != None:
            print("Error:",f"SKU {sku} already in inventory")
            return
        while(True):
            name,error = self.__input_name()
            if name == None:
                print("Error:",error)
            else:
                break
        while(True):
            price,error = self.__input_price()
            if price == None:
                print("Error:",error)
            else:
                break
        while(True):
            quantity,error = self.__input_quantity()
            if quantity == None:
                print("Error:",error)
            else:
                break

        # if we got to here, all vars in Product are valid so add to list and save file
        self.__products.append(Product(sku,name,price,quantity))
        self.save_to_file()


    def remove_product(self):
        sku = input("SKU to remove: ").upper()
        product = self.find_product(sku)
        if product == None:
            print("Error:","SKU not found")
            return
        self.__products.remove(product)
        self.save_to_file()


    def get_product(self):
        sku,error = self.__input_sku()
        if sku == None:
            print("Error:",error)
            return
        product = self.find_product(sku)
        if product == None:
            print("Error:",error)
            return
        print(product)


    def get_products_keyword(self):
        keyword = input("Keyword: ")
        if keyword == "":
            print("Error:","Keyword not found")
            return None
        for prod in self.__products:
            if keyword.lower() in prod.name.lower():
                print(prod)


    def get_all_products(self,name_sorted=False):
        if len(self.__products) == 0:
            print("Inventory is empty")
            return
        result_list = self.__products
        if name_sorted == True:
            result_list.sort(key=lambda p: p.name)
        for prod in result_list:
            print(prod)


    def update_product(self):
        sku,error = self.__input_sku()
        product = self.find_product(sku)
        if product == None:
            print("Error:","SKU not found")
            return
        name,error = self.__input_name()
        # print("updated name:",name)
        if name != None:
            product.name = name
        price,error = self.__input_price()
        # print("Updated price:",price)
        if price != None:
            product.price = price
        quantity,error = self.__input_quantity()
        # print("Updated quantity:",quantity)
        if quantity != None:
            product.quantity = quantity

        self.save_to_file()


    def get_inventory_report(self):
        quantity,error = self.__input_quantity()
        if quantity == None:
            print("Error:",error)
            return
        for prod in self.__products:
            if prod.quantity <= quantity:
                print(prod)


    def __input_sku(self):
        sku = input("SKU: ").upper()
        if sku == "":
            return None,"SKU can't be blank"
        return sku,""


    def __input_name(self):
        name = input("Name: ")
        if name == "":
            return None,"Name can't be blank"
        if "," in name:
            return None,"Name can't contain commas"
        return name,""


    def __input_price(self):
        try:
            price = input("Price: ")
            if price == "":
                return None,"Price can't be blank"
            price = float(price)
            if price < 0:
                return None,"Price must be 0 or greater"
        except TypeError, ValueError:
            return None,"Invalid price"
        return price,""


    def __input_quantity(self):
        try:
            quantity = input("Quantity: ")
            if quantity == "":
                return None,"Quantity can't be blank"
            quantity = int(quantity)
            if quantity < 0:
                return None,"Quantity must be 0 or greater"
        except TypeError, ValueError:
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
    inventory = InventoryManagement(filename)
    print_options()
    while True:
        choice = input("\nChoose an option (1-8): ").strip()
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
            break
        else:
            print("Error:","Invalid option")
            print_options()

