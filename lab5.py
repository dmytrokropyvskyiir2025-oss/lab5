class Bug:
    def __init__(self, description, severity, deadline, status, assignee):
        if severity < 1:
            raise ValueError("probl")

        self._description = description
        self.severity = severity
        self._deadline = deadline
        self._status = status
        self._assignee = assignee

    def __del__(self):
        print(f"Bug '{self._description}' has been deleted")

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value

    @property
    def severity(self):
        return self._severity

    @severity.setter
    def severity(self, value):
        if value < 1:
            raise ValueError("problemo")
        self._severity = value

    @property
    def deadline(self):
        return self._deadline

    @deadline.setter
    def deadline(self, value):
        self._deadline = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    @property
    def assignee(self):
        return self._assignee

    @assignee.setter
    def assignee(self, value):
        self._assignee = value

    def is_overdue(self, today_str):
        return self.status == "OPEN" and self.deadline < today_str

    def show_info(self):
        print(f"Description: {self._description}")
        print(f"Severity: {self._severity}")
        print(f"Deadline: {self._deadline}")
        print(f"Status: {self._status}")
        print(f"Assignee: {self._assignee}")
        print("-----------------------------")


class Backlog:
    def __init__(self):
        self.bugs = []

    def __del__(self):
        print("Backlog destroyed")

    def add_bug(self, bug):
        self.bugs.append(bug)

    def show_bugs_by_assignee_and_resolved(self, assignee):
        for bug in self.bugs:
            if bug.assignee == assignee and bug.status == "RESOLVED":
                bug.show_info()

    def sort_by_severity(self):
        self.bugs.sort(key=lambda bug: bug.severity, reverse=True)

    def show_all(self):
        for bug in self.bugs:
            bug.show_info()

    def show_overdue_open(self, today_str):
        print(f"overdue open bugs relative to date: {today_str}")
        found = False
        for bug in self.bugs:
            if bug.is_overdue(today_str):
                print("overdue")
                bug.show_info()
                found = True
        if not found:
            print("no overdue open bugs")
            print("-----------------------------")


def main():

    today_str = "2025-11-18"

    b1 = Bug("Button not working", 2, "2025-12-01", "OPEN", "Dmytro")
    b2 = Bug("App crashes on login", 5, "2025-11-20", "RESOLVED", "Artem")
    b3 = Bug("Text is misaligned", 1, "2025-11-10", "OPEN", "Dmytro")
    b4 = Bug("Payment error", 4, "2025-11-15", "OPEN", "Artem")

    backlog = Backlog()
    backlog.add_bug(b1)
    backlog.add_bug(b2)
    backlog.add_bug(b3)
    backlog.add_bug(b4)

    print("All bugs:")
    backlog.show_all()

    backlog.sort_by_severity()
    print("Sorted by severity:")
    backlog.show_all()

    backlog.show_overdue_open(today_str)

    print("Resolved bugs by Dmytro:")
    backlog.show_bugs_by_assignee_and_resolved("Dmytro")


if __name__ == "__main__":
    main()
