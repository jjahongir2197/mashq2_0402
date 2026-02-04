class EmergencyCall:
    def __init__(self, patient, address):
        self.patient = patient
        self.address = address
        self.status = "Kutilmoqda"

    def update(self, status):
        self.status = status


class EmergencyService:
    def __init__(self):
        self.calls = []

    def add_call(self, call):
        self.calls.append(call)

    def dispatch(self, index):
        self.calls[index].update("Yo‘lda")

    def resolve(self, index):
        self.calls[index].update("Yakunlandi")

    def report(self):
        for c in self.calls:
            print(c.patient, "|", c.address, "|", c.status)


es = EmergencyService()
es.add_call(EmergencyCall("Ali", "Chilonzor"))
es.dispatch(0)
es.report()
