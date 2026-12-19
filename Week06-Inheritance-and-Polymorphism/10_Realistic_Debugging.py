# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
class Sensor:
    def unit(self):
        return "unknown"
class Temperature(Sensor):
    def units(self):
        return "C"
print(Temperature().unit())
