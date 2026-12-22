class DataCleanerError(Exception):
    
    def __init__(self, message: str = "An unknown DataCleaner error occurred."):
        super().__init__(message)
        
class UnsupportedFileFormatError(DataCleanerError):
    def __init__(self, file_type: str):
        super().__init__(f"Unsupported file format: '{file_type}'.")


class ReaderError(DataCleanerError):

    def __init__(self, message: str = "Failed to read the input file."):
        super().__init__(message)


class WriterError(DataCleanerError):

    def __init__(self, message: str = "Failed to write the output file."):
        super().__init__(message)


class ValidationError(DataCleanerError):
    def __init__(self, message: str = "Data validation failed."):
        super().__init__(message)


class CleaningError(DataCleanerError):
    def __init__(self, message: str = "Data cleaning failed."):
        super().__init__(message)


class PipelineError(DataCleanerError):
    def __init__(self, message: str = "Pipeline execution failed."):
        super().__init__(message)


class ConfigurationError(DataCleanerError):
    def __init__(self, message: str = "Invalid configuration."):
        super().__init__(message)