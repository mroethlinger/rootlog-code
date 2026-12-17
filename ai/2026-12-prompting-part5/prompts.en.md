# Example prompts (the good versions)

## Count sales per product (script instead of calculating in chat)

```text
I have a sales list with the columns 'Date', 'Product', 'Quantity', 'Price per item'.
Write me a script in Python that counts the number of sales for each product and outputs the results in descending order.
The script should be runnable locally.
```

## Complete example with control values

```text
I want to know which three products generated the most revenue in 2026.
File sales.csv, separator semicolon, columns:
Date (DD.MM.YYYY); Product (Text); Quantity (pieces); Price (Euro, comma as decimal separator)
Returns are listed with a negative quantity in the list.
Example lines (invented):
03.02.2026;Lamp;2;19.90
05.02.2026;Chair;-1;49.00
Write a Python script that I can run locally. It should also output the
total number of lines read and the total sum, so I can check.
```
