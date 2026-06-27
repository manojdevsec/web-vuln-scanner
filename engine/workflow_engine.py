from engine.scanner import Scanner


class WorkflowEngine:

    def __init__(self):

        self.scanner = Scanner()

    def execute(self, context):

        return self.scanner.run(
            context
        )