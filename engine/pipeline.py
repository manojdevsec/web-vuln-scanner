class Pipeline:

    def __init__(self):

        self.steps = []

    def add_step(
        self,
        step
    ):

        self.steps.append(
            step
        )

    def execute(
        self,
        context
    ):

        for step in self.steps:

            context = step(
                context
            )

        return context