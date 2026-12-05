
# Hospital Invoice Management Using Mixins

## Problem Statement
Create reusable mixins for hospital invoices.

The invoice must support:
- Audit logging
- Timestamp tracking
- Soft deletion
- Saving invoice data

## Features
- Audit every save operation.
- Record timestamp processing.
- Check soft-delete status.
- Persist invoice data.
- Display Method Resolution Order (MRO).

## Concepts Used
- Multiple Inheritance
- Mixins
- Cooperative super()
- Method Resolution Order (MRO)
- Encapsulation

## Classes
1. AuditMixin: Records audit activity.
2. TimestampMixin: Handles timestamp activity.
3. SoftDeleteMixin: Handles soft deletion.
4. Base: Performs final persistence.
5. Invoice: Combines all mixins.

## Sample Input
```python
inv = Invoice(invoice_id=77)

inv.save()

print([c.__name__ for c in Invoice.__mro__])
print(inv.log)
```

## Sample Output
```text
['Invoice', 'AuditMixin', 'TimestampMixin', 'SoftDeleteMixin', 'Base', 'object']

['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
```

## Expected Result
The save operation follows the MRO order:

Audit → Timestamp → Soft Delete → Base Persistence.

Each mixin calls super().save() to continue the process.

## Important Note
MRO determines the order in which Python searches
for methods in multiple inheritance.
