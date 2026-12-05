
# Report Exporters Using ABC and Factory

## Problem Statement
Create a reporting system that exports data into
CSV, JSON and HTML formats.

Use an abstract Exporter class and a factory function
to select the required exporter.

## Features
- Export data into CSV.
- Export data into JSON.
- Export data into HTML.
- Select exporter using file extension.
- Reject unsupported formats.
- Prevent direct creation of abstract Exporter objects.

## Concepts Used
- Abstract Base Classes (ABC)
- Abstract Methods
- Inheritance
- Polymorphism
- Factory Pattern
- Dictionaries
- Exception Handling

## Classes
1. Exporter: Abstract base class.
2. CsvExporter: Exports CSV data.
3. JsonExporter: Exports JSON data.
4. HtmlExporter: Exports HTML data.

## Custom Exception
UnsupportedFormatError is raised when an
unsupported file format is requested.

## Sample Input
```python
rows = [
    {'id': 1, 'name': 'Asha'},
    {'id': 2, 'name': 'Ravi'}
]

get_exporter('csv').export(rows)
get_exporter('json').export(rows)
get_exporter('pdf')
```

## Sample Output
```text
id,name
1,Asha
2,Ravi

[{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]

UnsupportedFormatError: 'pdf' is not supported. Use: csv, json, html
```

## Expected Result
The factory returns the correct exporter object
based on the requested extension.

Unsupported formats raise an exception.

## Important Note
ABC prevents direct instantiation of Exporter.

The factory function creates the required exporter.

New export formats can be added without changing
the existing client code.
