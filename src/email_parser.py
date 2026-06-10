import re

def parse_email(file_path):

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    sender = re.search(r"From:\s*(.*)", content)
    receiver = re.search(r"To:\s*(.*)", content)
    subject = re.search(r"Subject:\s*(.*)", content)

    urls = re.findall(r'https?://\S+', content)

    return {
        "sender": sender.group(1) if sender else "",
        "receiver": receiver.group(1) if receiver else "",
        "subject": subject.group(1) if subject else "",
        "urls": urls
    }