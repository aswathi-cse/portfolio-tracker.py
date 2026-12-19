Stock Portfolio Tracker

A console app that calculates the value of stock holdings using fixed sample prices in USD. It does not fetch live market prices.

## Run in VS Code

1. Install Python 3 and the VS Code Python extension if needed.
2. Open this folder in VS Code and open `portfolio_tracker.py`.
3. Choose **Run Python File**, or enter `py .\portfolio_tracker.py` in the PowerShell terminal.
4. Enter a stock symbol and a positive whole number of shares. Type `DONE` to see the summary.

You can enter the same symbol multiple times. The quantities are added together.

## Save a CSV

After the summary, enter `y` to save `portfolio.csv` in the terminal's current folder. Saving again replaces that file.

## Example

Entering 2 AAPL shares and 1 TSLA share gives a total investment of $610.00 at the sample prices.

## Concepts used

- Dictionaries store prices and share quantities.
- `input()` and `print()` handle console interaction.
- Multiplication calculates each holding's value and addition calculates the total.
- The `csv` module saves the summary when requested.
