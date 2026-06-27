class Container:

    def __init__(
        self,
        config,
        logger,
        database
    ):

        self.config = config

        self.logger = logger

        self.database = database