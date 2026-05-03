from src.exceptions import BaseAPPException, BaseAPIException

class LLMNotConfigurated(BaseAPPException):
    pass

class PullRequestTemplateNotFound(BaseAPIException):
    default_detail = "Not found pull request template"
    default_status_code = 404
