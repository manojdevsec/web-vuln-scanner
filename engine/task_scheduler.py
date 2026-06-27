class TaskScheduler:

    def schedule(
        self,
        task,
        *args,
        **kwargs
    ):

        return task(
            *args,
            **kwargs
        )