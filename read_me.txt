To get started with this project, you'll need Python 3 and the sqlite3 library, which comes with Python. Simply run the main.py file to launch the application.

💻 Project Overview
This is a simple inventory management system built with Python and SQLite. It's a command-line application that helps you manage product information, including registration, updates, and stock tracking.

🚀 Key Features
Create Database: The crear_base() function sets up the database.db file and creates the Producto table if it doesn't already exist.

Register Product: Use registrar_producto() to add new products to the inventory.

Update Product: The actualizar_producto() function allows you to modify a product's name, quantity, and price using its ID.

Delete Product: The eliminar_producto() function removes a product from the database using its ID.

Search Product: Use buscar_producto() to retrieve a product's details by its ID.

Low Stock Report: The reporte_bajo_stock() function generates a list of all products with a quantity less than 10.

User Menu: The menu() function displays a user-friendly menu to navigate the different features.

🛠️ How to Use
Run the script: Execute the main.py file from your terminal.

Navigate the menu: Follow the on-screen prompts to choose an option from the menu.

Enter data: Provide the requested information (like product ID, name, quantity, and price) when prompted.

🐛 Known Issues and Improvements
Error Handling: The current version lacks robust error handling. For instance, it doesn't handle non-integer or non-float inputs correctly, which can cause the program to crash.

Product Display: There's no function to display all products. Adding a mostrar_producto() function would be a useful improvement.

Input Validation: The registrar_producto() function has a logic error in its SQL query. The ? placeholder is used incorrectly inside single quotes. It should be '?',?,?,?,?' but (nombre, cantidad, precio, categoria, descripcion) isn't passed as parameters to the .execute method.

Recursion: The registrar_producto() function calls itself at the end, which will lead to a recursion error. This should be removed.

🤝 Contributing
Feel free to fork the repository and submit pull requests with bug fixes or new features.

✍️ Author
This project was created by Mayli92