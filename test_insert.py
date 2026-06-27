from db_operations import insert_conversation
import uuid

response = insert_conversation(str(uuid.uuid4()))

print(response.data)