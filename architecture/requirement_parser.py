# architecture/requirement_parser.py

def extract_modules(requirement: str):
    modules = []

    keywords = {
        "auth": "Authentication Module",
        "login": "User Login System",
        "payment": "Payment Gateway",
        "video": "Video Processing Module",
        "pdf": "Document Parsing Module",
        "chat": "Chat/AI Module"
    }

    for key, value in keywords.items():
        if key in requirement.lower():
            modules.append(value)

    if not modules:
        modules.append("Core Processing Module")

    return modules
