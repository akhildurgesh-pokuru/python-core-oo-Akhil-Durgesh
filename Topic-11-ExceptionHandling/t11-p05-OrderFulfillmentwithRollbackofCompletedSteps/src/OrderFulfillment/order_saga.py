
def ok():
    return True


def fail():
    raise RuntimeError("Shipment creation failed")


def refund():
    return True


def release_stock():
    return True


def run_saga(steps):
    log = []
    completed_steps = []

    for name, action, compensate in steps:
        try:
            action()
            log.append(f"{name}:ok")
            completed_steps.append((name, compensate))

        except Exception:
            log.append(f"{name}:FAILED")

            # Run completed steps in reverse order
            for completed_name, rollback in reversed(completed_steps):
                try:
                    rollback()
                    log.append(f"{rollback.__name__}:ok")

                except Exception:
                    log.append(f"{rollback.__name__}:FAILED")

            break

    return log


steps = [
    ("reserve_stock", ok, release_stock),
    ("charge_card", ok, refund),
    ("create_shipment", fail, lambda: None)
]

print(run_saga(steps))
