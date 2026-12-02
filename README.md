# python-core-oo-Akhil-Durgesh
Python Core and Object-Oriented Python training programs.

Date: 30.12.2026

Implemented Files/Features:

         1) Electricity Bill
         2) Employee payslip Generator
         3) Normalise Vendor feeds
         4) Courier rate calculator
         5) Web hook Payload Validator

1) Electricity Bill Calculator:
   
         • Calculates the Electricity Bill based to the units.
         • First 100 units are free of use.
         • if Units are between 100 and 200, then multiply the units by 2.5.
         • if above 200, initially calculate from the units present between 100 and 200 with a price of 2.5 and then 4.5rs for above               200 units.
         • Fixed charge is 50.
         • Display Final fixed price with total units, energy charge, fixed charge, final price.
   
3) Employee Payslip Generator :
   
         • Take the Name, basic, hra_percentage, pf_percentage inputs from user.
         • calculates gross, pf, net pay from the user input.
         • Print's the final results.

5) Normalise Vendor Feeds :
   
         • Takes different types of inputs and returning with 2 decimal.
         • if value is none, it returns none.
         • if value not in int, float, str -> return's unsupported format.
         • other case -> converted into string by replacing spaces, commas with empty string.
         • Finally returning the decimal result.

7) Web hook Payload Validator :
   
         • This code defines the required structure of payment data using TypedDict.
         • It checks whether the given values have the correct data types and currency.
         • It collects and returns all validation errors in a list.
   
