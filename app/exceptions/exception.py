class AppError(Exception):
    def __init__(self, message:str = "Application error occured")->None:
        self.message = message
        super().__init__(message)
