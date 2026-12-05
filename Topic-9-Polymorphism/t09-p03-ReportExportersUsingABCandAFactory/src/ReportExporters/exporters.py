
from abc import ABC, abstractmethod
import csv
import json
from io import StringIO


class UnsupportedFormatError(Exception):
    pass


class Exporter(ABC):
    @abstractmethod
    def export(self, rows):
        pass


class CsvExporter(Exporter):
    def export(self, rows):
        if not rows:
            return ""

        output = StringIO()
        writer = csv.DictWriter(
            output,
            fieldnames=rows[0].keys(),
            lineterminator="\n"
        )

        writer.writeheader()
        writer.writerows(rows)

        return output.getvalue().rstrip("\n")


class JsonExporter(Exporter):
    def export(self, rows):
        return json.dumps(rows)


class HtmlExporter(Exporter):
    def export(self, rows):
        if not rows:
            return "<table></table>"

        headers = rows[0].keys()

        result = "<table><tr>"
        result += "".join(f"<th>{h}</th>" for h in headers)
        result += "</tr>"

        for row in rows:
            result += "<tr>"
            result += "".join(
                f"<td>{row[h]}</td>" for h in headers
            )
            result += "</tr>"

        result += "</table>"

        return result


def get_exporter(extension):
    exporters = {
        'csv': CsvExporter,
        'json': JsonExporter,
        'html': HtmlExporter
    }

    extension = extension.lower().lstrip('.')

    if extension not in exporters:
        raise UnsupportedFormatError(
            f"'{extension}' is not supported. Use: csv, json, html"
        )

    return exporters[extension]()


# Main Program
rows = [
    {'id': 1, 'name': 'Asha'},
    {'id': 2, 'name': 'Ravi'}
]

print(get_exporter('csv').export(rows))
print(get_exporter('json').export(rows))

try:
    print(get_exporter('pdf').export(rows))
except UnsupportedFormatError as e:
    print(f"UnsupportedFormatError: {e}")
