from store import Store
from basket import Basket
from products.product_factory import create_product
from promotions.promotion_factory import create_promotion

MENU = """
Store Menu
----------
1. List all products in store
2. Show total amount in store
3. Make an order
4. Quit
"""

def main():
    """Initialize the shop with its products and start the menu."""
    best_buy = Store()

    # Setup promotions
    second_half_price = create_promotion("second_half", title="Second Half price!")
    third_one_free = create_promotion("third_one_free", title="Third One Free!")
    thirty_percent = create_promotion("percent_discount", title="30% off!", percent=30)

    # Setup initial stock of inventory
    mac = create_product("standard", name="MacBook Air M2", price=1450, quantity=100)
    best_buy.add_promotion(second_half_price, mac)
    best_buy.add_product(mac)

    bose = create_product("standard", name="Bose QuietComfort Earbuds", price=250, quantity=500)
    best_buy.add_promotion(third_one_free, bose)
    best_buy.add_product(bose)

    pixel = create_product("standard", name="Google Pixel 7", price=500, quantity=250)
    best_buy.add_product(pixel)

    win = create_product("nonstocked", name="Windows License", price=125)
    best_buy.add_promotion(thirty_percent, win)
    best_buy.add_product(win)

    shipping = create_product("limited", name="Shipping", price=10, quantity=250, maximum=1)
    best_buy.add_product(shipping)

    start(best_buy)

def start(store: Store):
    """Run the main menu loop and dispatch the user's choice."""
    basket = Basket()
    while True:
        print(MENU)
        menu_answer = input("Please choose a number: ")
        match menu_answer:
            case "1":
                store.show_product_list()
            case "2":
                print(f"\nTotal of {store.get_total_quantity()} items in store")
            case "3":
                store.show_product_list()
                print("\nWhen you want to finish order, enter empty text.")
                while True:
                    product_answer = input("Which product # do you want? ")
                    if product_answer == "":
                        if basket.has_items():
                            try:
                                total = basket.order()
                                print(f"\nOrder made! Total payment: ${total}")
                                basket.clear_all()
                                product_list = store.get_all_products()
                            except ValueError as error_message:
                                print(error_message)
                        break
                    try:
                        product_number = store.product_in_store(product_answer)
                        product = store.find_product(product_number)
                    except ValueError as error_message:
                        print(error_message)
                        continue
                    while True:
                        product_amount = input("\nWhat amount do you want? ")
                        if product_amount == "":
                            continue
                        try:
                            quantity = store.product_amount_available(product_amount, product)
                            basket.add_item((product, quantity))
                        except ValueError as error_message:
                            print(error_message)
                            continue
                        print("\nProduct added to list!\n")
                        break
            case "4":
                break
            case _:
                pass

if __name__ == "__main__":
      main()
