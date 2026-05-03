class BaseAPIException(Exception):
    default_detail = "Internal Server Error"
    default_status_code = 500
    
    def __init__(self, detail: str | None=None, status_code: int | None=None):
        self.default_status_code = status_code if status_code else self.default_status_code
        self.default_detail = detail if detail else self.default_detail

class BaseAPPException(Exception):
    pass
