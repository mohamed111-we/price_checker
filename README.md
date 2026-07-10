# Price Checker Module for Odoo 18

This module is designed for **Odoo 18** to streamline price verification and printing processes by leveraging product barcodes.

## Key Features
* **Barcode-Driven Search:** The module allows you to retrieve product details instantly by scanning or entering the product barcode.
* **Smart Dynamic Interface:** To ensure a clean and efficient user experience, the module features dynamic field visibility:
    * **When the barcode is invalid or empty:** All product details (Name, Price, Discount, Type) and the "Print Label" button remain hidden.
    * **When a valid barcode is entered:** The product details appear automatically, and the "Print Label" button is enabled.
* **Instant Printing:** Clicking the "Print Label" button triggers an immediate action to open the printer dialog for the selected product.

## Requirements
* Odoo 18 Community or Enterprise Edition.

## How to Use
1. Install the module in your Odoo database.
2. Navigate to the module's menu and open the **Price Checker Wizard**.
3. Enter the product barcode.
4. If the barcode is valid, the product information (Name, Price, Discount, Type) will appear, and you can proceed to click the **Print Label** button to initiate the printing process.

## Troubleshooting
If you encounter empty outputs during printing:
* **Update the Module:** After any code changes, ensure you navigate to the **Apps** menu in Odoo, find `price_checker`, and click **Upgrade** to apply the new changes.
* **Check Server Logs:** Monitor your Odoo terminal logs during the print process; any template errors (such as `QWebException`) will be displayed there.

## Contribution
Contributions, issues, and feature requests are welcome! 

---
*Developed by Mohamed Yehya*
