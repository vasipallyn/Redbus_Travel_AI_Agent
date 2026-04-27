import sys


class custom_exception(Exception):
    def __init__(self,message: str, error_detail: Exception = None):
        self.error_message = self.get_detailed_error_message(message, error_detail)
        super().__init__(self.error_message)
    @staticmethod
    def get_detailed_error_message(message: str, error_detail: Exception = None):
        _,_, exc_tb = sys.exc_info()
        file_name = exc_tb.tb_frame.f_code.co_filename
        line_number = exc_tb.tb_lineno
        error_message = f"Error occurred in file: {file_name} at line: {line_number} with message: {str(error_detail)}"
        return f"{message} | {error_detail}  | file : {file_name} | line number: {line_number}"
    def __str__(self):
        return f"CustomException (Error Detail: {self.error_message}): {super().__str__()}"