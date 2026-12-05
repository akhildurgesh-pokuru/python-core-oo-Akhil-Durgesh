
class Base:
    def save(self):
        self.log.append("base:persisted")


class SoftDeleteMixin:
    def save(self):
        self.log.append("softdelete:check")
        super().save()

    def delete(self):
        self.is_deleted = True


class TimestampMixin:
    def save(self):
        self.log.append("timestamp:set")
        super().save()


class AuditMixin:
    def save(self):
        self.log.append("audit:begin")
        super().save()


class Invoice(
    AuditMixin,
    TimestampMixin,
    SoftDeleteMixin,
    Base
):
    def __init__(self, invoice_id):
        self.invoice_id = invoice_id
        self.log = []
        self.is_deleted = False


# Main Program
inv = Invoice(invoice_id=77)

inv.save()

print([c.__name__ for c in Invoice.__mro__])
print(inv.log)
