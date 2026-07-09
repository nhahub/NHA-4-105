from datetime import datetime

def get_pipeline_timestamp():

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

print(get_pipeline_timestamp())